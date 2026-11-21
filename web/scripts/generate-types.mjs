import { execFileSync } from "node:child_process";
import { readFile, writeFile } from "node:fs/promises";
import { resolve } from "node:path";
import { compile } from "json-schema-to-typescript";
const python = process.env.FLOWTRACE_PYTHON || resolve("../.venv/Scripts/python.exe");
const schema = JSON.parse(execFileSync(python, ["scripts/export_web_schemas.py"], { cwd: "..", encoding: "utf8" }));
const output = await compile(schema, "WebContracts", { bannerComment: "/* Generated from Python Pydantic DTOs. Run npm run schemas; do not edit. */", additionalProperties: false, unreachableDefinitions: true, maxItems: 0 });
for (const [path, value] of [["lib/generated.ts", output], ["lib/schema.json", JSON.stringify(schema, null, 2) + "\n"]]) {
  if (process.argv.includes("--check")) {
    if (await readFile(path, "utf8") !== value) throw new Error(`Schema drift: ${path}`);
  } else await writeFile(path, value);
}
console.log("Canonical Pydantic / TypeScript schemas agree.");
