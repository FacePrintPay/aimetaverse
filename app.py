from fastapi import FastAPI
app=FastAPI(title='aimetaverse')
@app.get('/api/health')
def h(): return {'status':'ok','node':'aimetaverse'}
