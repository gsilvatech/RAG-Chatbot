"use client";

import { useState, useRef, useEffect } from "react";
import { ragApi } from "@/services/api";

type Message = {
  role: "user" | "ai";
  content: string;
};

export default function Home() {
  const [file, setFile] = useState<File | null>(null);
  const [uploadStatus, setUploadStatus] = useState<
    "idle" | "uploading" | "success" | "error"
  >("idle");
  const [messages, setMessages] = useState<Message[]>([
    {
      role: "ai",
      content: "Hello! Upload a PDF document and ask me anything about it.",
    },
  ]);
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      setFile(e.target.files[0]);
      setUploadStatus("idle");
    }
  };

  const handleUpload = async () => {
    if (!file) return;
    setUploadStatus("uploading");

    try {
      await ragApi.uploadDocument(file);
      setUploadStatus("success");
    } catch (error) {
      console.error(error);
      setUploadStatus("error");
    }
  };

  const handleSendMessage = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMsg = input.trim();
    setInput("");
    setMessages((prev) => [...prev, { role: "user", content: userMsg }]);
    setIsLoading(true);

    try {
      const response = await ragApi.sendMessage(userMsg);
      setMessages((prev) => [
        ...prev,
        { role: "ai", content: response.answer },
      ]);
    } catch (error) {
      console.error(error);
      setMessages((prev) => [
        ...prev,
        {
          role: "ai",
          content: "Sorry, an error occurred while processing your question.",
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col md:flex-row h-screen bg-white text-slate-900 font-sans overflow-hidden">
      {/* SIDEBAR */}
      <aside className="w-full md:w-80 bg-slate-50 border-b md:border-b-0 md:border-r border-slate-200 p-4 md:p-6 flex flex-col .flex-shrink-0 z-10">
        <div className="mb-4 md:mb-8 flex justify-between items-center md:block">
          <div>
            <h1 className="text-lg md:text-xl font-bold tracking-tight text-slate-900">
              RAG Chatbot
            </h1>
            <p className="text-xs md:text-sm text-slate-500 mt-1">
              AI document analysis
            </p>
          </div>
        </div>

        <div className="flex-1">
          <h2 className="hidden md:block text-sm font-semibold mb-4 text-slate-700 uppercase tracking-wider">
            1. Knowledge Base
          </h2>

          {/* Dropzone */}
          <label className="flex flex-col items-center justify-center w-full h-16 md:h-32 border-2 border-slate-400 border-dashed rounded-lg cursor-pointer bg-white hover:bg-slate-50 transition-colors shadow-sm">
            <div className="flex flex-col items-center justify-center text-center px-4">
              <p className="text-xs md:text-sm text-slate-600 font-medium break-all line-clamp-1">
                {file ? file.name : "Click to attach a PDF"}
              </p>
            </div>
            <input
              type="file"
              className="hidden"
              accept=".pdf"
              onChange={handleFileChange}
            />
          </label>

          <button
            onClick={handleUpload}
            disabled={
              !file ||
              uploadStatus === "uploading" ||
              uploadStatus === "success"
            }
            className="w-full mt-3 md:mt-4 bg-black text-white py-2 md:py-2.5 px-4 rounded-lg text-sm font-medium hover:bg-slate-800 disabled:bg-slate-200 disabled:text-slate-400 disabled:cursor-not-allowed transition-all shadow-sm"
          >
            {uploadStatus === "uploading"
              ? "Processing..."
              : uploadStatus === "success"
                ? "Document Ready!"
                : "Upload Document"}
          </button>

          {uploadStatus === "success" && (
            <p className="text-xs text-emerald-600 mt-2 md:mt-3 font-semibold text-center">
              ✓ Upload successfully!
            </p>
          )}
        </div>
      </aside>

      {/* MAIN AREA (CHAT) */}
      <main className="flex-1 flex flex-col relative bg-white min-h-0">
        {/* Message History */}
        <div className="flex-1 overflow-y-auto p-4 md:p-8 pb-28 md:pb-32">
          <div className="max-w-3xl mx-auto space-y-4 md:space-y-6">
            {messages.map((msg, index) => (
              <div
                key={index}
                className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}
              >
                <div
                  className={`max-w-[90%] md:max-w-[85%] rounded-2xl px-5 py-3 md:px-6 md:py-4 shadow-sm text-[14px] md:text-[15px] leading-relaxed ${
                    msg.role === "user"
                      ? "bg-black text-white rounded-tr-sm"
                      : "bg-slate-100 border border-slate-200 text-slate-800 rounded-tl-sm whitespace-pre-wrap"
                  }`}
                >
                  {msg.content}
                </div>
              </div>
            ))}
            {isLoading && (
              <div className="flex justify-start">
                <div className="bg-slate-100 border border-slate-200 text-slate-500 rounded-2xl rounded-tl-sm px-5 py-3 md:px-6 md:py-4 shadow-sm text-[14px] md:text-[15px] flex items-center space-x-2">
                  <span className="animate-pulse font-medium">
                    Analyzing document...
                  </span>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>
        </div>

        {/* Input Field */}
        <div className="absolute bottom-0 left-0 right-0 p-4 md:p-6 bg-gradient-to-top from-white via-white to-transparent">
          <form
            onSubmit={handleSendMessage}
            className="max-w-3xl mx-auto relative bg-white rounded-full shadow-md border border-slate-300"
          >
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder={
                uploadStatus === "success"
                  ? "Ask a question..."
                  : "Upload a PDF first..."
              }
              disabled={uploadStatus !== "success" || isLoading}
              className="w-full bg-transparent rounded-full pl-5 md:pl-6 pr-24 md:pr-32 py-3 md:py-4 text-sm focus:outline-none focus:ring-2 focus:ring-black disabled:opacity-50 transition-shadow text-slate-900"
            />
            <button
              type="submit"
              disabled={
                !input.trim() || uploadStatus !== "success" || isLoading
              }
              className="absolute right-1.5 md:right-2 top-1.5 md:top-2 bottom-1.5 md:bottom-2 bg-black text-white px-4 md:px-6 rounded-full text-sm font-medium hover:bg-slate-800 disabled:bg-slate-200 disabled:text-slate-400 disabled:cursor-not-allowed transition-all"
            >
              Send
            </button>
          </form>
        </div>
      </main>
    </div>
  );
}
