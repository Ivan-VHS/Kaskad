#!/usr/bin/env node
/**
 * Enforce Kaskad's canonical Markdown math delimiters and renderer-safe subset.
 * Display math uses $$...$$; inline math uses $...$.
 * Legacy \[...\] and \(...\) delimiters are rejected outside code.
 * Named operators use \text{...}; checks ignore prose and code examples.
 */
import fs from "node:fs";
import path from "node:path";

const ROOT = process.cwd();
const SKIP = new Set([".git", "node_modules", "build", "dist", ".venv", "__pycache__"]);
const MARKDOWN = /\.md$/i;
const FORBIDDEN = /\\(?:operatorname\*?|DeclareMathOperator|mathrm)(?=\s|\{|$)/g;
const MATH_SPAN = /\$\$[\s\S]*?\$\$|\$(?!\$)[^$\r\n]+\$/g;
const LEGACY_DELIMITER = /(?<!\\)\\(?:\[|\]|\(|\))/g;
const BACKTICK = String.fromCharCode(96);
const INLINE_CODE = new RegExp(BACKTICK + "+[^\\r\\n]*?" + BACKTICK + "+", "g");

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
    const trimmed = line.trimStart();
    const marker = trimmed[0];
    const fenceStart = (marker === BACKTICK || marker === "~")
      ? new RegExp("^" + marker + "{3,}").test(trimmed)
      : false;

    if (fenceStart) {
      let width = 0;
      while (trimmed[width] === marker) width++;
      if (fenceChar === null) {
        fenceChar = marker;
        fenceWidth = width;
      } else if (marker === fenceChar && width >= fenceWidth) {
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
    visible.push(line);
  }

  return visible.join("\n").replace(INLINE_CODE, "");
}

function lineNumber(source, offset) {
  return source.slice(0, offset).split("\n").length;
}

const errors = [];
const files = walk(ROOT).sort();

for (const file of files) {
  const source = fs.readFileSync(file, "utf8");
  const visible = stripCode(source);

  for (const match of visible.matchAll(LEGACY_DELIMITER)) {
    errors.push(
      path.relative(ROOT, file) + ":" +
      lineNumber(source, match.index) + ": legacy math delimiter " +
      match[0] + "; use $$...$$ for display math or $...$ for inline math"
    );
  }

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
    " Markdown files; canonical delimiters and renderer-safe macros verified.");
}
