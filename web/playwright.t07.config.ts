import {defineConfig} from '@playwright/test';
import base from './playwright.config';
export default defineConfig({...base,testMatch:'**/t07-performance.spec.ts',testIgnore:[],timeout:120000,reporter:[['list'],['json',{outputFile:'../artifacts/t07/performance-playwright.json'}]],outputDir:'../output/playwright/t07-performance'});
