FROM node:20-alpine

WORKDIR /app

# 의존성 먼저 설치 (캐시 활용)
COPY package.json ./
RUN npm install

# 소스 복사
COPY . .

EXPOSE 3000

# 개발 서버 실행 (코드 수정 자동 반영)
CMD ["npm", "run", "dev"]
