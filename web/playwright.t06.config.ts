import { defineConfig } from "@playwright/test";
import base from "./playwright.config";

export default defineConfig({
 ...base, testMatch:"**/t06.spec.ts", testIgnore:[],
 reporter:[["list"],["html",{outputFolder:"../output/playwright/t06/report",open:"never"}],
  ["json",{outputFile:"../artifacts/t06-browser/playwright.json"}]],
 outputDir:"../output/playwright/t06/results",
 webServer:[
  {command:"..\\.venv\\Scripts\\python.exe ..\\scripts\\t06_browser_backend.py",url:"http://127.0.0.1:8000/api/v1/investigations",reuseExistingServer:false,timeout:30000,env:{FLOWTRACE_E2E_TOKEN:process.env.FLOWTRACE_E2E_TOKEN!}},
  {command:"npm run start",url:"http://127.0.0.1:3000",reuseExistingServer:false,timeout:60000,env:{NEXT_TELEMETRY_DISABLED:"1"}},
 ],
});
