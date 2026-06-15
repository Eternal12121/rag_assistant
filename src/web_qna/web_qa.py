import requests
import ollama

# Replace with your SerpAPI key
SERP_API_KEY = "934c27d4237da4d43e79e71a9902ab369c10f19f2e9e6f1096fa4f922c3b6dfc"


def search_web(query):
    url = "https://serpapi.com/search.json"

    params = {
        "engine": "google",
        "q": query,
        "api_key": SERP_API_KEY,
        "num": 5
    }

    try:
        response = requests.get(url, params=params, timeout=30)
        data = response.json()

        print("\n" + "=" * 60)
        print("🌐 SERPAPI DEBUG")
        print("Query:", query)
        print("Status Code:", response.status_code)

        if "error" in data:
            print(" SERPAPI ERROR:", data["error"])

        print("\n ANSWER BOX:")
        print(data.get("answer_box"))

        organic_results = data.get("organic_results", [])

        print("\n Organic Results Found:", len(organic_results))

        for i, result in enumerate(organic_results[:5], start=1):
            print(f"\nResult {i}")
            print("Title:", result.get("title", ""))
            print("Snippet:", result.get("snippet", ""))

        print("=" * 60)

        return data

    except Exception as e:
        print(" Exception:", str(e))
        return {"error": str(e)}


def answer_from_web(query):
    results = search_web(query)

    # Handle API errors
    if "error" in results:
        return f" SerpAPI Error: {results['error']}"

    # --------------------------------------------------
    # 1. Use Google's Answer Box first
    # --------------------------------------------------
    answer_box = results.get("answer_box")

    if answer_box:
        if answer_box.get("answer"):
            return answer_box["answer"]

        if answer_box.get("snippet"):
            return answer_box["snippet"]

        if answer_box.get("title"):
            return answer_box["title"]

    # --------------------------------------------------
    # 2. Use Knowledge Graph if available
    # --------------------------------------------------
    knowledge_graph = results.get("knowledge_graph")

    if knowledge_graph:
        title = knowledge_graph.get("title", "")
        description = knowledge_graph.get("description", "")

        if title and description:
            return f"{title}\n\n{description}"

    # --------------------------------------------------
    # 3. Get organic search results
    # --------------------------------------------------
    organic_results = results.get("organic_results", [])

    if not organic_results:
        return " No search results returned from SerpAPI."

    # --------------------------------------------------
    # 4. Direct answer for simple factual queries
    # --------------------------------------------------
    simple_keywords = [
        "who is",
        "what is",
        "ceo",
        "capital",
        "founder",
        "president"
    ]

    if any(keyword in query.lower() for keyword in simple_keywords):
        first = organic_results[0]

        title = first.get("title", "")
        snippet = first.get("snippet", "")

        if title or snippet:
            return f"{title}\n\n{snippet}"

    # --------------------------------------------------
    # 5. Build context for Ollama
    # --------------------------------------------------
    search_context = []

    for result in organic_results[:5]:
        title = result.get("title", "")
        snippet = result.get("snippet", "")

        if title or snippet:
            search_context.append(
                f"Title: {title}\nSnippet: {snippet}"
            )

    context = "\n\n".join(search_context)

    print("\n📄 CONTEXT SENT TO OLLAMA:")
    print(context[:1500])

    prompt = f"""
You are a factual search assistant.

Use ONLY the search results provided.

Rules:
1. Answer the user's question directly.
2. Prefer current facts over speculation.
3. If multiple results disagree, choose the most widely supported current answer.
4. Keep the answer concise.
5. Do not make up information.
6. If the answer is not present in the search results, say:
   "I could not find that information in the search results."

Search Results:
{context}

Question:
{query}

Answer:
"""

    response = ollama.chat(
        model="llama3.1:8b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response["message"]["content"]

    print("\n OLLAMA ANSWER:")
    print(answer)

    return answer