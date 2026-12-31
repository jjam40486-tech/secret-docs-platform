import { useEffect, useState } from 'react'

export default function App() {
  const [status, setStatus] = useState('확인 중...')

  useEffect(() => {
    // 같은 주소(nginx)로 /api 요청 → nginx가 백엔드로 전달
    fetch('/api/health')
      .then((r) => r.json())
      .then((d) => setStatus(`백엔드 연결됨 (status: ${d.status}, DB: ${d.db})`))
      .catch(() => setStatus('백엔드 연결 실패 — 컨테이너 상태 확인 필요'))
  }, [])

  return (
    <div style={{ fontFamily: 'sans-serif', padding: 40, lineHeight: 1.6 }}>
      <h1>비밀문서 열람·관제 플랫폼</h1>
      <p style={{ color: '#666' }}>프로젝트 뼈대 — 아래는 전 계층 연결 확인용입니다.</p>
      <p>프론트 → nginx → 백엔드 → DB 상태:</p>
      <p style={{ fontWeight: 'bold', color: status.includes('실패') ? 'crimson' : 'green' }}>
        {status}
      </p>
    </div>
  )
}
