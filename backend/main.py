from fastapi import FastAPI

# Create FastAPI app
app = FastAPI()

# Root endpoint
@app.get("/")
def root():
    return {"message": "RetailIQ API is running 🚀"}
