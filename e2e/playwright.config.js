import { defineConfig, devices } from '@playwright/test'

export default defineConfig({
  testDir: './tests',               // 테스트 파일이 있는 폴더
  use: {
    baseURL: 'http://localhost',    // 우리 사이트 주소 (nginx 통해 접속)
    trace: 'on-first-retry',        // 실패 시 과정 기록 (디버깅용)
  },
  reporter: 'html',                 // 결과를 HTML 리포트로
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
  ],
})
