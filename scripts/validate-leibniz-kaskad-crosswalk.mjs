import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const manifestPath = path.join(root, "docs/LEIBNIZ_KASKAD_CROSSWALK.v1.json");
const manifest = JSON.parse(fs.readFileSync(manifestPath, "utf8"));

function assert(ok, message) {
  if (!ok) throw new Error(message);
}

function walk(dir) {
  const out = [];
  for (const item of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, item.name);
    if (item.isDirectory()) out.push(...walk(full));
    else out.push(path.relative(root, full).split(path.sep).join("/"));
  }
  return out;
}

const bridgeIds = new Set();
const familyIds = new Set();
const seenDocs = new Set();
const seenSupport = new Set();
const allowed = new Set(manifest.status_vocabulary);

assert(manifest.program_id === "KASKAD-LEIBNIZ-MATHEMATICAL-SYNTHESIS-1", "Unexpected program ID");
assert(manifest.kaskad_snapshot.repository === "Ivan-VHS/Kaskad", "Unexpected Kaskad repository");
assert(manifest.bridges.length === 20, "Expected 20 typed bridges");
assert(manifest.leibniz_research_families.length === 12, "Expected 12 Leibniz research families");

for (const family of manifest.leibniz_research_families) {
  assert(/^LBN-\d{2}$/.test(family.id), "Invalid Leibniz family ID: " + family.id);
  assert(!familyIds.has(family.id), "Duplicate Leibniz family: " + family.id);
  familyIds.add(family.id);
  assert(family.references.length > 0, "Missing references: " + family.id);
}
for (const bridge of manifest.bridges) {
  assert(/^LK-\d{2}$/.test(bridge.id), "Invalid bridge ID: " + bridge.id);
  assert(!bridgeIds.has(bridge.id), "Duplicate bridge ID: " + bridge.id);
  bridgeIds.add(bridge.id);
  assert(allowed.has(bridge.status), "Invalid bridge status: " + bridge.id);
  assert(bridge.leibniz.every(id => familyIds.has(id)), "Unknown Leibniz family in " + bridge.id);
  assert(bridge.kaskad.length > 0 && bridge.obligations.length > 0, "Unanchored bridge: " + bridge.id);
}

for (const item of manifest.kaskad_document_inventory) {
  assert(item.path.startsWith("docs/"), "Documentation path outside docs/: " + item.path);
  assert(!seenDocs.has(item.path), "Duplicate documentation path: " + item.path);
  seenDocs.add(item.path);
  assert(item.bridge_ids.length > 0 && item.bridge_ids.every(id => bridgeIds.has(id)), "Bad bridge links: " + item.path);
  assert(fs.existsSync(path.join(root, item.path)), "Missing inventory document: " + item.path);
}
for (const item of manifest.support_artifact_inventory) {
  assert(!seenSupport.has(item.path), "Duplicate support path: " + item.path);
  seenSupport.add(item.path);
  assert(item.bridge_ids.every(id => bridgeIds.has(id)), "Unknown support bridge: " + item.path);
  assert(fs.existsSync(path.join(root, item.path)), "Missing support artifact: " + item.path);
}

const generated = new Set(manifest.generated_outputs);
const docsRoot = path.join(root, "docs");
const currentDocs = walk(docsRoot).filter(p => /\.(md|json|ya?ml)$/.test(p) && !generated.has(p)).sort();
const recordedDocs = [...seenDocs].sort();
assert(currentDocs.length === manifest.kaskad_snapshot.documentation_files,
  "Current docs/ count differs from snapshot; refresh the inventory");
assert(currentDocs.length === recordedDocs.length, "Documentation inventory length mismatch");
for (let i = 0; i < currentDocs.length; i++) {
  assert(currentDocs[i] === recordedDocs[i],
    "Documentation inventory drift at " + currentDocs[i] + " versus " + recordedDocs[i]);
}
assert(seenSupport.size === manifest.kaskad_snapshot.non_document_files,
  "Support inventory count differs from snapshot");

for (const output of manifest.generated_outputs) {
  assert(fs.existsSync(path.join(root, output)), "Missing generated output: " + output);
}
assert(manifest.formal_results.length >= 7, "Formal results inventory is incomplete");
for (const result of manifest.formal_results) {
  assert(result.sources.every(p => fs.existsSync(path.join(root, p))), "Missing source for " + result.id);
}

console.log("OK: " + seenDocs.size + " Kaskad documents, " + seenSupport.size +
  " support files, " + bridgeIds.size + " bridges, " +
  familyIds.size + " Leibniz families and " +
  manifest.formal_results.length + " formal result records.");
console.log("All snapshot files are accounted for. This validates inventory integrity, not mathematical truth.");
