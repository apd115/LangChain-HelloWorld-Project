from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()


def main():
    print("Hello from langchain-helloworld-project!")
    
    info = '''A content marketing campaign is a time-bound, coordinated set of content pieces created to achieve a specific business goal.

Creating an effective content marketing campaign relies on a clear strategy, defined metrics, and consistent execution. This makes it easier for you to measure what works, improve what doesn’t, and generate long-term return on investment.

Here are the eight steps to create a content marketing campaign:

Define your campaign goals and success metrics. Set clear, realistic goals and decide how you’ll measure progress so you know what success looks like from the start.
Identify your audience and buyer personas. Narrow your focus to the people most likely to benefit from your content, ensuring everything you create feels relevant and intentional.
Choose content marketing channels. Select the platforms where your audience already spends time and where your resources can have the biggest impact.
Conduct content and competitor research. Learn what already works in your niche, identify gaps, and uncover opportunities before creating new content.
Develop a detailed content marketing plan and calendar. Turn strategy into action with timelines and a publishing schedule you can realistically maintain.
Start creating content. Produce content that matches each channel’s format, user expectations, and intent, while maintaining consistent quality.
Distribute and promote your content. Use social media, email, and other channels to make sure your content gets seen.
Monitor, analyze, and optimize your campaign performance. Use data to refine your strategy, double down on what works, and continuously improve results.
Taken together, these steps let you build a focused, measurable content marketing campaign that improves with every iteration and supports sustainable business growth.'''
   
    summary_template = '''Give me the summary of {info} in 4 points'''

    summary_prompt_template = PromptTemplate( input_variables=["info"], template = summary_template)
    # llm = ChatOpenAI(temperature = 0, model = "gpt-5" )
    llm = ChatOllama(temperature = 0, model="gemma4:e2b")
    chain = summary_prompt_template | llm
    response = chain.invoke({"info" : info})
    print(response.content)


    


if __name__ == "__main__":
    main()
