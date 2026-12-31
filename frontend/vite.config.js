import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    host: '0.0.0.0',
    port: 3000,
    // nginx(80) 뒤에서 HMR(코드 자동 반영)이 동작하도록
    hmr: { clientPort: 80 },
  },
})
