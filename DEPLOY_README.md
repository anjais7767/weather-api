# Deploy Weather API to Cloud

## Option 1: Railway (Easiest)

1. **Create Railway account**: https://railway.app
2. **Install Railway CLI**:
   ```bash
   curl -fsSL https://railway.app/install.sh | sh
   ```

3. **Deploy**:
   ```bash
   cd /Users/anand/Documents/local
   railway login
   railway init
   railway up
   ```

4. **Get the URL** from Railway dashboard

## Option 2: Render (Free tier available)

1. **Create Render account**: https://render.com
2. **Connect GitHub repo** or use web interface
3. **Deploy Flask app** with Python runtime

## Option 3: Vercel (Serverless)

1. **Create Vercel account**: https://vercel.com
2. **Deploy** using Vercel CLI:
   ```bash
   npm install -g vercel
   cd /Users/anand/Documents/local
   vercel --prod
   ```

## Test Your Deployed API

Once deployed, test with:
```bash
curl https://your-app-url.com/weather/NewYork
curl https://your-app-url.com/temperature/London
```

## Tell Claude

"Here's my weather API: https://your-app-url.com
You can call /weather/<location> and /temperature/<location> to get weather data."