import test from "node:test";import assert from "node:assert/strict";import{readFileSync}from"node:fs";
const c=JSON.parse(readFileSync(new URL("../reaper-runtime.adoption.v1.json",import.meta.url),"utf8"));
test("Reaper owns the required language routes",()=>{assert.equal(c.runtime_authority.mandatory,true);assert.deepEqual(Object.keys(c.format_routes).sort(),[".gdr",".ka",".most",".opl",".ptl"]);});
test("GodRa obligations are not reported as proof",()=>{assert.equal(c.host_boundary.finite_experiment_is_not_proof,true);assert.equal(c.host_boundary.proof_obligation_is_not_certificate,true);assert.match(c.format_routes[".gdr"].execution_boundary,/proof certificates/i);});
