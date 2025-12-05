import type React from "react"

interface Message {
  id: string
  type: "user" | "mars"
  content: string
}

interface ChatMessagesProps {
  messages: Message[];
  isLoading: boolean;
  messagesEndRef: React.RefObject<HTMLDivElement | null>;
}


export default function ChatMessages({ messages, isLoading, messagesEndRef }: ChatMessagesProps) {
  return (
    <div className="flex-1 overflow-y-auto py-6 sm:py-8 px-2 space-y-4 scrollbar-hide">
      {messages.map((message) => (
        <div
          key={message.id}
          className={`flex animate-fadeIn ${message.type === "user" ? "justify-end" : "justify-start"}`}
        >
          <div
            className={`max-w-xs sm:max-w-sm md:max-w-md px-4 sm:px-5 py-3 sm:py-4 rounded-3xl break-words ${
              message.type === "user"
                ? "bg-primary text-primary-foreground rounded-br-sm shadow-lg"
                : "bg-gradient-to-br from-accent to-secondary text-foreground rounded-bl-sm shadow-lg shadow-accent/30"
            }`}
          >
            <p className="text-sm sm:text-base leading-relaxed">{message.content}</p>
          </div>
        </div>
      ))}

      {isLoading && (
        <div className="flex justify-start animate-fadeIn">
          <div className="bg-gradient-to-br from-accent to-secondary text-foreground px-5 py-4 rounded-3xl rounded-bl-sm shadow-lg shadow-accent/30">
            <div className="flex gap-1.5">
              <div
                className="w-2 h-2 bg-foreground rounded-full animate-bounce"
                style={{ animationDelay: "0ms" }}
              ></div>
              <div
                className="w-2 h-2 bg-foreground rounded-full animate-bounce"
                style={{ animationDelay: "150ms" }}
              ></div>
              <div
                className="w-2 h-2 bg-foreground rounded-full animate-bounce"
                style={{ animationDelay: "300ms" }}
              ></div>
            </div>
          </div>
        </div>
      )}

      <div ref={messagesEndRef} />
    </div>
  )
}
