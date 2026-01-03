class ContextStore:
    def __init__(self):
        self.data = []

    def add(self, source, content):
        self.data.append({
            "source": source,
            "content": content
        })

    def get_full_context(self):
        return "\n".join([d["content"] for d in self.data])
