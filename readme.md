# 📝 blogGen — Serverless AI Blog Generator on AWS  
A fully serverless, provider-agnostic AI blog generation system powered by **AWS Lambda**, **API Gateway**, **S3**, and pluggable LLM backends such as **OpenRouter** and **AWS Bedrock**.

This project demonstrates how to build a **production-ready, event-driven content generation engine** that receives a topic through an HTTP request, generates a high-quality blog article using an LLM provider, and automatically stores the generated content in Amazon S3.


## 🌟 Key Features

### 🔌 Provider-Agnostic LLM Architecture
The system supports multiple AI providers (via `providers.py`):
- **OpenRouter (default)** — flexible API with access to multiple LLMs  
- **AWS Bedrock (optional)** — enterprise-grade LLM deployments  

Switching providers is environment-variable based and requires no code changes.

### ⚡ Fully Serverless Deployment
The entire workflow is built using AWS-native services:
- **API Gateway** → receives blog generation requests  
- **AWS Lambda** → executes `app.py`  
- **S3** → stores generated blog content  

Autoscaling, pay-per-use, no servers to manage.


## 🏗️ Architecture Overview


Client Request → API Gateway → Lambda (app.py) → LLM Provider (OpenRouter / Bedrock)
|
└── Stores result in S3


## 📂 Project Structure
```
blogGen/
│── app.py # Lambda entrypoint for blog generation
│── providers.py # Provider abstraction layer
│── requirements.txt # Dependencies for building Lambda layer
│── .env # Local environment variables
│── readme.md
│── .gitignore
```

# 🔧 AWS Lambda Layer Strategy (Dependency Packaging)

AWS Lambda does **not** allow installing libraries dynamically during execution.  
All external packages (e.g., `requests`, `boto3`, `pydantic`, etc.) must be packaged inside a **Lambda Layer**.

Below is the recommended **workflow to build, update, version, and upload** Lambda layers.

## 🧱 1️⃣ Create the Lambda Layer Folder Structure

Inside your project root:

```bash
mkdir -p lambda_layer/python
```
Lambda expects dependencies inside a python/ subdirectory.

## 📦 2️⃣ Install Dependencies Into the Layer
You must install using -t python/ :

``` bash
pip install -r requirements.txt -t lambda_layer/python
```

## 📁 3️⃣ Zip the Layer

From inside the lambda_layer/ directory:

```bash
cd lambda_layer
zip -r9 ../lambda_layer.zip .
cd ..
```
The final file must contain:

```bash
python/...
not just the libraries themselves.
```
## ☁️ 4️⃣ Upload the Layer to AWS
Using AWS Console

- Go to Lambda → Layers → Create Layer
- Upload lambda_layer.zip
- Choose runtime → Python 3.x
- Save
- Attach the layer to your Lambda function

# 🛠 Tech Stack

- AWS Lambda
- API Gateway
- S3
- OpenRouter API
- AWS Bedrock
- Python 3.x
- boto3


