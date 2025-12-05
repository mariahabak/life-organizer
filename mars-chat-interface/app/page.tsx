"use client";

import { useState, useRef, useEffect } from "react";
import ChatHeader from "../components/chat-header";
import ChatMessages from "../components/chat-messages";
import ChatInput from "../components/chat-input";
import FloatingStars from "../components/floating-stars";

interface Message {
  id: string;
  type: "user" | "mars";
  content: string;
}

export default function Home() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: "1",
      type: "mars",
      content:
        "🌟 Hello there , I'm mars , your friendly universe companion , How can I make your day sparkle ? ",
    },
  ]);

  const [isLoading, setIsLoading] = useState(false);

  // CORRECTLY TYPED REF
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Auto scroll
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  // ------------------------------------
  // 🔗 Send message to Python backend
  // ------------------------------------
  async function sendToPython(message: string) {
    const res = await fetch("http://127.0.0.1:5000/ask", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message }),
    });

    if (!res.ok) {
      throw new Error("Backend error");
    }

    return await res.json();
  }

  // ------------------------------------
  // ✉️ Handle user sending a message
  // ------------------------------------
  const handleSendMessage = async (text: string) => {
    if (!text.trim()) return;

    // Add user message
    const userMessage: Message = {
      id: Date.now().toString(),
      type: "user",
      content: text,
    };
    setMessages((prev) => [...prev, userMessage]);

    setIsLoading(true);

    try {
      const data = await sendToPython(text);

      const marsMessage: Message = {
        id: (Date.now() + 1).toString(),
        type: "mars",
        content:
          data.message ||
          data.advice ||
          data.plan ||
          "✨ Mars is thinking…",
      };

      setMessages((prev) => [...prev, marsMessage]);
    } catch (error) {
      console.error("Error talking to server", error);

      const errorMessage: Message = {
        id: (Date.now() + 1).toString(),
        type: "mars",
        content: "⚠️ I had trouble connecting to your Life Organizer 🤖. Try again?",
      };

      setMessages((prev) => [...prev, errorMessage]);
    }

    setIsLoading(false);
  };

  // ------------------------------------

  return (
    <main className="min-h-screen bg-gradient-to-br from-background via-accent to-accent-secondary overflow-hidden relative">
      <FloatingStars />

      <div className="flex flex-col h-screen max-w-2xl mx-auto px-4 sm:px-6 relative z-10">
        <ChatHeader />

        <ChatMessages
          messages={messages}
          isLoading={isLoading}
          messagesEndRef={messagesEndRef}
        />

        <ChatInput onSendMessage={handleSendMessage} isLoading={isLoading} />
      </div>
    </main>
  );
}
