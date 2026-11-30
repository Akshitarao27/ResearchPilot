import axios from "axios";

const API_BASE_URL = "http://127.0.0.1:8000";

export const askResearchQuestion = async (
  query,
  documentId,
  chatHistory = []
) => {
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/research/ask`,
      {
        query: query,
        document_id: documentId,
        chat_history: chatHistory,
      }
    );

    return response.data;

  } catch (error) {
    console.error(
      "Research API Error:",
      error.response?.data || error.message
    );

    throw error;
  }
};