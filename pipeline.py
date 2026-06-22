from agents import build_agent, build_reader_agent, writer_chain, critic_chain

def run_research_pipeline(topic)->dict:
    state ={}
    
    print("\n"+" ="*50)
    print("Step 1 -search agent is working...")
    print("="*50)
    search_agent = build_agent()
    search_result = search_agent.invoke({
        "messages":[("user",f"Find recent and reliable information on the topic: {topic}")]
    })
    state['search_result']=search_result['messages'][-1].content
    
    print("\n search result: \n", state['search_result'])
    
    print("\n"+"="*50)
    print("Step 2 - reader agent is working...")
    print("="*50)
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages":[("user",f"Based on the following search results about '{topic}'," f"pick the most relevant URL and scrape it for deeper content.\n\n" f"Search Results:\n{state['search_result'][:800]}")]
    })
    
    state['scraped_content']=reader_result['messages'][-1].content
    print("\n scraped content: \n", state['scraped_content'])
    
    # Step 3 - writer chain
    print("\n"+"="*50)
    print("Step 3 - writer is drafting report...")
    print("="*50)
    
    resarch_combined = (
        f"Search Results:\n{state['search_result']}\n\n"
        f"Detailed Scraped Content:\n{state['scraped_content']}"
    )
    state['report']=writer_chain.invoke({
        "topic": topic,
        "research": resarch_combined
    })
    
    print("\n drafted report: \n", state['report'])
    
    # Step 4 - critic chain
    print("\n"+"="*50)
    print("Step 4 - critic is evaluating the report...")
    print("="*50)
    state['feedback']=critic_chain.invoke({
        "report": state['report']
    })
    print("\n critique: \n", state['feedback'])
    
    return state

if __name__=="__main__":
    topic = input("\nEnter a research topic: ")
    run_research_pipeline(topic)