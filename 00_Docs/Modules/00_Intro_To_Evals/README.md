# 📊 Intro to Evaluation

Today, we’ll focus on building a strong foundation for evaluating AI systems. You’ll get your environment ready, reflect on your progress so far, and take your first steps into evals.

📚 **Learning Outcomes**
- Ensure environments are setup and ready for May 18 kickoff.
- Vibe check your AI Engineer Challenge.
- Begin basic llm-as-a-judge evaluations.


   
## 📜 Recommended Reading

1. Read [Agent Engineering: A New Discipline](https://www.blog.langchain.com/agent-engineering-a-new-discipline/) to prepare for AI Engineering
2. Read [In Defense of AI Evals](https://www.sh-reya.com/blog/in-defense-ai-evals/) to prepare for vibe checking
3. If you do not have an idea yet, please chat with [ChatGPT Use Cases for Work](https://chatgpt.com/g/g-h5aUtVu0G-chatgpt-use-cases-for-work) before class!
4. We recommend checking out the [Language Models are Few-Shot Learners (2020)](https://arxiv.org/abs/2005.14165) and [Chain-of-Thought (2022)](https://arxiv.org/abs/2201.11903) papers this week.
5. [LLM-as-a-Judge](https://en.wikipedia.org/wiki/LLM-as-a-Judge)
6. [Self-Refine](https://arxiv.org/abs/2303.17651) (Mar 2023)
# 🗺️ Overview

From the outset, as we investigate RAG evaluation and assessment, it’s important to note that the driving question behind LLM applications since ChatGPT came onto the market is “Are my LLM app outputs… good?  right?  correct?  useful?  unbiased?  reliable?”  The way we answer this question depends on the application we’re building and what task it completes or what problem it solves.

<aside>
🤔

What if we had a generic framework to answer the “Is my app good, right, or correct?” question?

</aside>


## 📊 Metrics-Driven Development

Metrics-Driven Development (MDD) is a data-centric way to drive product development.  It requires evaluating and monitoring key metrics over time, ***especially before and after we change anything*** within our LLM application.

In short, we can break it down into three steps:

1.  Establish baseline
2. Change stuff that potentially improves retrieval
3. Recalculate metrics

Upon recalculation, we can ask ourselves whether or not improvement has occurred!

Note that MDD doesn’t require the absolute value of our metrics to be deeply meaningful; rather, the ***change*** in metrics matters.  Are we increasing or decreasing our metrics?

We can use this approach to assess the impact of changing components throughout our RAG application, from document loading, text splitting, and advanced prompting and retrieval strategies, to swapping out vector stores, embedding models, or LLM chat models.  We can even use these metrics to assess the impact of fine-tuning, which we’ll do later in the course!   



# 🎸 Vibe Checking

Every time we build an application, we need to evaluate the application.  We need to test it, like a user would!

The pattern is simple: build, evaluate, iterate.

Vibe checking is the simplest form of evaluation, and it allows us to test and critique various aspects of performance by providing a large array of inputs and looking at corresponding outputs. Vibe checking is largely a qualitative practice, and we can think of it as an informal term for a cursory unstructured, non-comprehensive **evaluation of LLM-powered systems**. The idea is to loosely evaluate our applications to cover significant and crucial functions where failure would be immediately noticeable and severe.

In essence, it's a first look to ensure your system isn't experiencing catastrophic failure; that is, there is nothing obvious going on that is likely to make our users have a really bad time.
