import {defineConfig} from '@playwright/test';
export default defineConfig({testDir:'tests',testMatch:'**/*.spec.ts',use:{baseURL:'http://127.0.0.1:5174/shibata-population-lab/'},webServer:{command:'npm run dev -- --host 127.0.0.1 --port 5174',url:'http://127.0.0.1:5174/shibata-population-lab/',reuseExistingServer:true}});
