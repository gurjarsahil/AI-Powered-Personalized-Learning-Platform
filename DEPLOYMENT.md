# Deploy on Vercel and Render

Use one GitHub repository:

https://github.com/gurjarsahil/AI-Powered-Personalized-Learning-Platform

## 1. Deploy Backend on Render

1. Open Render and choose **New > Blueprint**.
2. Connect the GitHub repository.
3. Render will read `render.yaml` and create:
   - `ai-learning-platform-api`
   - `ai-learning-platform-db`
4. When Render asks for unsynced environment variables, set:
   - `OPENAI_API_KEY`: your OpenAI API key
   - `BACKEND_CORS_ORIGINS`: your Vercel app URL, for example `https://your-app.vercel.app`
5. Deploy the Blueprint.
6. After deployment, copy your backend URL:
   - Example: `https://ai-learning-platform-api.onrender.com`
7. Test:
   - `https://ai-learning-platform-api.onrender.com/health`
   - `https://ai-learning-platform-api.onrender.com/docs`

Important: the backend image includes AI/ML dependencies such as Sentence Transformers and FAISS, so use at least the Render Starter web service plan for reliable builds.

## 2. Deploy Frontend on Vercel

1. Open Vercel and choose **Add New > Project**.
2. Import the same GitHub repository.
3. Set **Root Directory** to:

```text
frontend
```

4. Vercel should detect Next.js automatically.
5. Add this environment variable:

```text
NEXT_PUBLIC_API_URL=https://ai-learning-platform-api.onrender.com
```

6. Deploy.

## 3. Final CORS Update

After Vercel gives you the final frontend URL, return to Render and update:

```text
BACKEND_CORS_ORIGINS=https://your-vercel-project.vercel.app
```

Then redeploy the Render backend.

## Why This Setup Works

- Vercel deploys only the `frontend` folder.
- Render deploys the FastAPI backend from `backend/Dockerfile`.
- Render creates PostgreSQL from `render.yaml`.
- The backend normalizes Render's PostgreSQL connection URL for async SQLAlchemy.
- The frontend calls the backend through `NEXT_PUBLIC_API_URL`.

## Common Issues

- If login fails in the browser, check `NEXT_PUBLIC_API_URL` on Vercel.
- If the browser shows CORS errors, update `BACKEND_CORS_ORIGINS` on Render.
- If Render build runs out of memory, upgrade the backend service plan.
- If `/docs` works but the frontend does not, the API URL is the likely issue.
