const PRODUCTION_API_URL = "https://rag-chatbot-yhfb.onrender.com";

function resolveApiBaseUrl(): string {
  const configured = process.env.NEXT_PUBLIC_API_URL?.trim().replace(/\/$/, "");

  const baseUrl = (
    configured ||
    (process.env.NODE_ENV === "production"
      ? PRODUCTION_API_URL
      : "http://localhost:8000")
  ).replace("rag-chatbot-vhfb.onrender.com", "rag-chatbot-yhfb.onrender.com");

  return `${baseUrl}/api`;
}

const API_BASE_URL = resolveApiBaseUrl();

export const ragApi = {
  // Hits Pipeline 1 route (Upload)
  uploadDocument: async (file: File) => {
    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch(`${API_BASE_URL}/documents/upload`, {
      method: "POST",
      body: formData,
    });

    if (!response.ok) {
      throw new Error("Failed to upload the document.");
    }
    return response.json();
  },

  // Hits Pipeline 2 route (Chat)
  sendMessage: async (question: string) => {
    const response = await fetch(`${API_BASE_URL}/chat/send_message`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ question }),
    });

    if (!response.ok) {
      throw new Error("Failed to fetch AI response.");
    }
    return response.json();
  },
};
