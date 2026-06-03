from llama_cpp import Llama

class LocalLLM:

    def __init__(self):
        self.llm = Llama(
            model_path='models/tinyllama.gguf',
            n_ctx=1024,
            n_threads=4
        )

    def ask(self, prompt):

        output = self.llm(
            prompt,
            max_tokens=100,
            stop=['User:', 'Assistant:']
        )

        return output['choices'][0]['text']