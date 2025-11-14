import boto3
import botocore.config
import json

from datetime import datetime
from dotenv import load_dotenv
import os
import requests

load_dotenv(override=True)

# Reuse a single HTTP session for performance
SESSION = requests.Session()
OPENROUTER_API_KEY=os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL=os.getenv("OPENROUTER_MODEL")

def hosted_headers():
    """Return (headers, url, model) for the first configured provider."""
    
    openrouter_key = OPENROUTER_API_KEY
    

    if openrouter_key:
        return (
            {
                "Authorization": f"Bearer {openrouter_key}",
                "HTTP-Referer": "https://localhost",
                "X-Title": "ARC RAG",
            },
            "https://openrouter.ai/api/v1/chat/completions",
            OPENROUTER_MODEL,
        )

   

    raise RuntimeError("No hosted LLM credentials found")


def chat_hosted(messages):
    """
    Call the configured hosted LLM with OpenAI-style chat messages:
    messages = [{"role": "...", "content": "..."}]
    """
    headers, url, model = hosted_headers()

    # OpenRouter & Together use OpenAI-style completion API
    if "openrouter.ai" in url :
        payload = {
            "model": model,
            "messages": messages,
            "temperature": 0.2,
        }
        response = SESSION.post(url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

    raise RuntimeError("No hosted LLMs model found")


def blog_generate_using_bedrock(blogtopic:str)-> str:
    prompt=f"""<s>[INST]Human: Write a 200 words blog on the topic {blogtopic}
    Assistant:[/INST]
    """
    
    """
    body for bedrock model
    uncomment the below code to use bedrock
    
    """

    # body={
    #     "prompt":prompt,
    #     "max_gen_len":512,
    #     "temperature":0.5,
    #     "top_p":0.9
    # }

    try:
        """
        bedrock call to generate blog using bedrock model
        uncomment the below code to use bedrock
        """
        # bedrock=boto3.client("bedrock-runtime",region_name="us-east-1",
        #                      config=botocore.config.Config(read_timeout=300,retries={'max_attempts':3}))
        # response=bedrock.invoke_model(body=json.dumps(body),modelId="meta.llama2-13b-chat-v1")

        # response_content=response.get('body').read()
        # response_data=json.loads(response_content)
        # print(response_data)
        # blog_details=response_data['generation']
        # return blog_details

        messages = [
            {"role": "system", "content": "Act as a blog writer" },
            {"role": "user", "content": f"Ins: {prompt}"},
        ]
        completion = chat_hosted(messages)
        return completion
    
    except Exception as e:
        print(f"Error generating the blog:{e}")
        return ""

"""
Use the below function to save the generated blog to s3
uncomment the function and the related code in lambda_handler to use it
"""
# def save_blog_details_s3(s3_key,s3_bucket,generate_blog):
#     s3=boto3.client('s3')

#     try:
#         s3.put_object(Bucket = s3_bucket, Key = s3_key, Body =generate_blog )
#         print("Code saved to s3")

#     except Exception as e:
#         print("Error when saving the code to s3")



def lambda_handler(event, context):
    # TODO implement
    event=json.loads(event['body'])
    blogtopic=event['blog_topic']

    generate_blog=blog_generate_using_bedrock(blogtopic=blogtopic)
    
    """
    Use the below code to save the generated blog to s3
    uncomment the code to use it
    """
    # if generate_blog:
    #     current_time=datetime.now().strftime('%H%M%S')
    #     s3_key=f"blog-output/{current_time}.txt"
    #     s3_bucket='aws_bedrock_course1'
    #     save_blog_details_s3(s3_key,s3_bucket,generate_blog)


    # else:
    #     print("No blog was generated")
    
    
    print(generate_blog)
    
    return{
        'statusCode':200,
        'body':json.dumps(generate_blog)
    }

    




