from bedrock_utils import valid_prompt, query_knowledge_base, generate_response

model_id = "arn:aws:bedrock:us-east-1::foundation-model/amazon.nova-lite-v1:0"  # Replace with your actual model ID
kb_id = "8R414A0RFP"  # Replace with your actual KB ID
prompt = "How do I operate a bulldozer safely?"

if valid_prompt(prompt, model_id):
    print("prompt: ", prompt)
    results = query_knowledge_base(prompt, kb_id)
    print("Knowledge Base Results:")
    for r in results:
        print(r['content']['text'])

    response = generate_response(prompt, model_id)
    print("LLM Response:")
    print(response)
else:
    print("Prompt not related to heavy machinery.")