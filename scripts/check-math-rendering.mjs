#!/usr/bin/env node
/**
 * Validate the renderer-safe subset used by Kaskad mathematical Markdown.
 * Named operators use \text{...}; unsupported operator/font macros are rejected
 * only inside actual math spans, not in prose or code examples.
 */
import fs from "node:fs";
import path from "node:path";

const ROOT = process.cwd();
const SKIP = new Set([".git", "node_modules", "build", "dist", ".venv", "__pycache__"]);
const MARKDOWN = /\.md$/i;
const FORBIDDEN = /\\(?:operatorname\*?|DeclareMathOperator|mathrm)\b/g;
const MATH_SPAN = /\$\$[\s\S]*?\$\$|\$[^$\r\n]+\$|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)/g;

function walk(directory, output = []) {
  for (const entry of fs.readdirSync(directory, { withFileTypes: true })) {
    if (SKIP.has(entry.name)) continue;
    const fullPath = path.join(directory, entry.name);
    if (entry.isDirectory()) walk(fullPath, output);
    else if (entry.isFile() && MARKDOWN.test(entry.name)) output.push(fullPath);
  }
  return output;
}

function stripCode(markdown) {
  const lines = markdown.split(/\r?\n/);
  const visible = [];
  let fenceChar = null;
  let fenceWidth = 0;

  for (const line of lines) {
    const fence = line.match(/^\s{0,3}(\`{3,}|~{3,})/);
    if (fence) {
      const marker = fence[1];
      if (fenceChar === null) {
        fenceChar = marker[0];
        fenceWidth = marker.length;
      } else if (marker[0] === fenceChar && marker.length >= fenceWidth) {
        fenceChar = null;
        fenceWidth = 0;
      }
      visible.push("");
      continue;
    }
    if (fenceChar !== null) {
      visible.push("");
      continue;
    }
    visible.push(line.replace(/(\`+)([\s\S]*?)\1/g, ""));
  }
  return visible.join("\n");
}

function lineNumber(source, offset) {
  return source.slice(0, offset).split("\n").length;
}

const errors = [];
const files = walk(ROOT).sort();

for (const file of files) {
  const source = fs.readFileSync(file, "utf8");
  const visible = stripCode(source);
  for (const span of visible.matchAll(MATH_SPAN)) {
    const formula = span[0];
    for (const match of formula.matchAll(FORBIDDEN)) {
      errors.push(
        path.relative(ROOT, file) + ":" +
        lineNumber(source, span.index + match.index) + ": unsupported math macro " +
        match[0] + "; use \\text{FunctionName} instead"
      );
    }
  }
}

if (errors.length) {
  for (const error of errors) console.error("ERROR: " + error);
  process.exitCode = 1;
} else {
  console.log("Math rendering check passed: " + files.length +
    " Markdown files; no forbidden macros in math spans.");
}
