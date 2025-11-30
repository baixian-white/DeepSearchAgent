from tavily import TavilyClient

# 1. 用你的 Tavily API Key 替换这里
API_KEY = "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"

def main():
    # 2. 初始化 Tavily 客户端
    client = TavilyClient(api_key=API_KEY)

    # 3. 发起一次简单搜索
    response = client.search("What is Tavily?")

    # 4. 打印返回结果，检查结构
    print("Raw response:\n", response)
    print("\nAnswer field:\n", response.get("answer", "No 'answer' field"))

if __name__ == "__main__":
    main()
