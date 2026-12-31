import { test, expect } from '@playwright/test'

// 가장 기본 확인: 사이트가 뜨고 전 계층(프론트→백엔드→DB)이 연결되는지
test('홈 화면이 뜨고 백엔드까지 연결된다', async ({ page }) => {
  await page.goto('/')                                   // http://localhost 접속
  await expect(page).toHaveTitle(/비밀문서/)              // 탭 제목에 '비밀문서' 포함
  await expect(page.getByText(/이상없음/))                // '이상없음' 문구가
    .toBeVisible({ timeout: 10000 })                     // 10초 안에 화면에 뜨는지
})
