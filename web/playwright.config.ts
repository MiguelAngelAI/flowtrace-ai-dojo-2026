import { defineConfig, devices } from "@playwright/test";
import { randomBytes } from "node:crypto";
process.env.FLOWTRACE_E2E_TOKEN ||= randomBytes(32).toString("hex");
const run = process.env.FLOWTRACE_E2E_RUN;
if(run && !/^[a-z0-9-]+$/.test(run)) throw new Error("Invalid local test run name");
const output = run ? `../output/playwright/${run}` : "../output/playwright";
const artifacts = `../artifacts/${run || "t05"}`;
export default defineConfig({
 testDir:"./e2e",testIgnore:["**/t06.spec.ts","**/t07-performance.spec.ts"],expect:{timeout:7000},fullyParallel:false,workers:1,retries:0,timeout:60000,
 reporter:[["list"],["html",{outputFolder:`${output}/report`,open:"never"}],["json",{outputFile:`${artifacts}/playwright.json`}]],
 outputDir:`${output}/results`,
 use:{...devices["Desktop Chrome"],baseURL:"http://127.0.0.1:3000",viewport:{width:1600,height:1100},actionTimeout:10000,trace:"off",screenshot:"off",video:"off"},
 webServer:[
  {command:"..\\.venv\\Scripts\\python.exe ..\\scripts\\t05_browser_backend.py",url:"http://127.0.0.1:8000/api/v1/investigations",reuseExistingServer:false,timeout:30000,env:{FLOWTRACE_E2E_TOKEN:process.env.FLOWTRACE_E2E_TOKEN}},
  {command:"npm run start",url:"http://127.0.0.1:3000",reuseExistingServer:false,timeout:60000,env:{NEXT_TELEMETRY_DISABLED:"1"}},
 ],
});
