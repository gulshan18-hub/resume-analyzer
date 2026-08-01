http://localhost:5000# Resume Analyzer - Deployment Guide

This guide covers deploying the resume analyzer to various cloud platforms.

## Local Docker Testing

### Prerequisites
- Docker installed on your machine
- Docker Compose (optional, but recommended)

### Option 1: Using Docker Compose (Recommended)

```bash
cd "path\to\resume analyzer"
docker-compose up --build
```

Then open `http://localhost:5000` in your browser.

### Option 2: Manual Docker Build

```bash
# Build the image
docker build -t resume-analyzer .

# Run the container
docker run -p 5000:5000 resume-analyzer
```

## Cloud Deployment Options

### 1. **Heroku** (Easiest for beginners)

#### Prerequisites
- Heroku account (free tier available)
- Heroku CLI installed
- Git installed

#### Steps

1. Login to Heroku:
   ```bash
   heroku login
   ```

2. Create a new Heroku app:
   ```bash
   heroku create your-resume-analyzer
   ```

3. Deploy using Procfile (already included):
   ```bash
   git push heroku main
   ```

4. View your app:
   ```bash
   heroku open
   ```

5. View logs:
   ```bash
   heroku logs --tail
   ```

#### Important Notes
- The `Procfile` is configured to work with Heroku
- Free tier has limitations (sleeps after 30 mins of inactivity)
- Upgrade to paid plans for production use

---

### 2. **Railway.app** (Recommended - Modern, Free Tier)

#### Prerequisites
- Railway.app account (sign up free)
- GitHub account (for easy deployment)
- Git installed

#### Steps

1. Push your code to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/your-username/resume-analyzer
   git push -u origin main
   ```

2. Go to [railway.app](https://railway.app)

3. Click "New Project" → "Deploy from GitHub"

4. Select your repository

5. Railway auto-detects Docker and deploys automatically

6. Your app will be live with a URL like: `your-app.railway.app`

#### Advantages
- Generous free tier
- No sleep/inactivity timeouts
- Simple GitHub integration
- Built-in environment variables

---

### 3. **DigitalOcean App Platform**

#### Prerequisites
- DigitalOcean account ($5/month)
- GitHub account
- Git installed

#### Steps

1. Push code to GitHub (see Railway steps above)

2. Go to DigitalOcean dashboard

3. Click "Create" → "Apps"

4. Connect your GitHub repository

5. DigitalOcean auto-detects Dockerfile and deploys

6. Your app will be live with a custom domain

---

### 4. **AWS (EC2 or Elastic Beanstalk)**

#### Using Elastic Beanstalk (Easiest)

```bash
# Install EB CLI
pip install awsebcli

# Initialize your app
eb init -p docker resume-analyzer

# Create environment
eb create resume-analyzer-env

# Deploy
eb deploy

# Open in browser
eb open
```

---

### 5. **Google Cloud Run** (Containerized)

```bash
# Build and push to Google Container Registry
gcloud builds submit --tag gcr.io/PROJECT_ID/resume-analyzer

# Deploy
gcloud run deploy resume-analyzer \
  --image gcr.io/PROJECT_ID/resume-analyzer \
  --platform managed \
  --region us-central1 \
  --memory 1Gi \
  --allow-unauthenticated
```

---

## Environment Variables

Create a `.env` file for local development or set via your platform's dashboard:

```
FLASK_ENV=production
DEBUG=False
```

For cloud platforms, set these in:
- **Heroku**: `heroku config:set KEY=VALUE`
- **Railway**: Environment variables tab in dashboard
- **DigitalOcean**: App Spec settings

---

## Production Checklist

- [ ] Docker builds successfully
- [ ] App runs without errors on localhost
- [ ] All file uploads work
- [ ] API endpoints respond correctly
- [ ] Environment variables are set
- [ ] CORS is properly configured
- [ ] Error handling works
- [ ] App handles timeouts gracefully

---

## Monitoring & Logs

### Heroku
```bash
heroku logs --tail
heroku logs --source app
```

### Railway
View logs in the Railway dashboard under "Deployments"

### Docker
```bash
docker logs <container_id>
```

---

## Cost Comparison

| Platform | Free Tier | Notes |
|----------|-----------|-------|
| Heroku | Limited | Sleeps after 30 mins inactivity |
| Railway | $5 credit/month | Generous, no auto-sleep |
| DigitalOcean | $5/month | Reliable, simple pricing |
| Google Cloud Run | $0.40/M requests | Pay per use |
| AWS | Limited | Complex pricing |

---

## Troubleshooting

### "Module not found" errors
- Ensure all packages are in `requirements.txt`
- Check Python version compatibility (3.11 recommended)

### Port already in use
- Docker: `docker kill <container_id>`
- Local: Change port in `docker-compose.yml`

### Timeout errors
- Increase gunicorn timeout in Dockerfile: `--timeout 180`
- PDF parsing can be slow for large files

### Large file uploads failing
- Check cloud platform file upload limits
- Default is usually 16MB in Flask

### CORS errors in browser
- Flask-CORS is already configured for all origins
- Check browser console for exact error

---

## Next Steps

1. **Choose a platform** (Railway recommended for ease)
2. **Follow deployment steps** for your platform
3. **Test the deployed app** with sample data
4. **Share the link** with users
5. **Monitor logs** for errors

For help: Check your platform's documentation or GitHub issues.
