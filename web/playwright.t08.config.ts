import {defineConfig} from '@playwright/test';
import {randomBytes} from 'node:crypto';
process.env.FLOWTRACE_E2E_TOKEN ||= randomBytes(32).toString('hex');
const run=process.env.FLOWTRACE_T08_RUN;
const session=process.env.FLOWTRACE_T08_SESSION||'';if(session&&!/^[a-z0-9-]{1,48}$/.test(session))throw new Error('Invalid capture session');
const prefix=session?`${session}/`:'';
if(!['run-1','run-2'].includes(run||''))throw new Error('Choose FLOWTRACE_T08_RUN run-1 or run-2');
export default defineConfig({testDir:'./e2e',testMatch:'**/t08.capture.ts',workers:1,retries:0,timeout:300000,expect:{timeout:10000},
 reporter:[['list'],['json',{outputFile:`../artifacts/t08/captures/${prefix}${run}/playwright.json`}]],outputDir:`../output/playwright/t08/${prefix}${run}`,
 use:{baseURL:'http://127.0.0.1:3000',viewport:{width:1920,height:1080},headless:true,actionTimeout:10000,video:{mode:'on',size:{width:1920,height:1080}},screenshot:'off',trace:'off'},
 webServer:[{command:'..\\.venv\\Scripts\\python.exe ..\\scripts\\t08_browser_backend.py',url:'http://127.0.0.1:8000/api/v1/investigations',reuseExistingServer:false,timeout:45000,env:{FLOWTRACE_E2E_TOKEN:process.env.FLOWTRACE_E2E_TOKEN!,FLOWTRACE_T08_RUN:run!,FLOWTRACE_T08_SESSION:session}},
 {command:'npm run start',url:'http://127.0.0.1:3000',reuseExistingServer:false,timeout:60000,env:{NEXT_TELEMETRY_DISABLED:'1'}}]});
