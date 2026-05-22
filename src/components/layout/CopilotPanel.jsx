import React, { useState, useRef, useEffect } from 'react'
import { Send } from 'lucide-react'
import useStore from '../../store/useStore'
import { clsx } from 'clsx'

const CopilotPanel = () => {
  const { messages, sendMessage, isThinking } = useStore()
  const [input, setInput] = useState('')
  const historyRef = useRef(null)

  useEffect(() => {
    if (historyRef.current) {
      historyRef.current.scrollTop = historyRef.current.scrollHeight
    }
  }, [messages, isThinking])

  const handleSend = () => {
    if (!input.trim() || isThinking) return
    sendMessage(input)
    setInput('')
  }

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  return (
    <div className="w-[340px] flex flex-col border-l z-20 shadow-[-10px_0_30px_rgba(0,0,0,0.5)] glass-panel border-white/[0.05]">
      {/* Agent Header */}
      <div className="p-6 border-b border-white/[0.05] flex items-center space-x-4 bg-black/20">
        <div className="relative">
          <svg width="36" height="36" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" className="filter drop-shadow-[0_0_12px_#3b82f6]">
            <path d="M12 2L20.6603 7V17L12 22L3.33975 17V7L12 2Z" fill="#3b82f6" fillOpacity="0.1" stroke="#3b82f6" strokeWidth="1.5"/>
          </svg>
        </div>
        <div>
          <div className="text-white font-bold tracking-widest text-sm">NEXUS COPILOT</div>
          <div className="text-gray-400 text-[10px] flex items-center mt-1">
            <span className="w-1.5 h-1.5 rounded-full bg-green-500 mr-1.5"></span> Online
          </div>
        </div>
      </div>

      {/* Chat History */}
      <div ref={historyRef} className="flex-1 overflow-y-auto p-6 space-y-6">
        {messages.map((msg, idx) => (
          <div key={idx} className={clsx("flex flex-col", msg.role === 'user' ? "items-end" : "items-start")}>
            <div className={clsx("text-[10px] text-gray-500 mb-1", msg.role === 'user' ? "pr-1" : "pl-1")}>
              {msg.role === 'user' ? 'YOU' : 'COPILOT'}
            </div>
            <div className={clsx(
              "max-w-[90%] rounded-xl p-3.5 text-[13px] leading-relaxed shadow-lg backdrop-blur-md border",
              msg.role === 'user' ? "bg-white/[0.05] border-white/10 text-white rounded-tr-sm" : "bg-[#3b82f6]/10 border-[#3b82f6]/20 text-blue-50 rounded-tl-sm"
            )}>
              {msg.text}
            </div>
          </div>
        ))}
        {isThinking && (
          <div className="flex items-start">
            <div className="bg-[#3b82f6]/10 border border-[#3b82f6]/20 rounded-xl rounded-tl-sm p-3 flex space-x-1.5">
              <div className="w-1.5 h-1.5 bg-[#3b82f6] rounded-full animate-bounce"></div>
              <div className="w-1.5 h-1.5 bg-[#3b82f6] rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
              <div className="w-1.5 h-1.5 bg-[#3b82f6] rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
            </div>
          </div>
        )}
      </div>

      {/* Chat Input */}
      <div className="p-4 bg-black/20 border-t border-white/[0.05]">
        <div className="bg-[#0A0A0E] rounded-xl p-1 flex items-end border border-white/10 focus-within:border-[#3b82f6]/50 focus-within:shadow-[0_0_15px_rgba(59,130,246,0.15)] transition-all">
          <textarea
            rows={2}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask copilot to generate a node..."
            className="bg-transparent border-none outline-none text-white text-[13px] flex-1 placeholder-gray-600 p-3 resize-none font-sans"
          ></textarea>
          <button 
            onClick={handleSend}
            disabled={isThinking || !input.trim()}
            className="m-1.5 w-8 h-8 rounded-lg bg-white/[0.05] flex shrink-0 items-center justify-center hover:bg-[#3b82f6] hover:text-white transition-all disabled:opacity-50 text-gray-400"
          >
            <Send className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  )
}

export default CopilotPanel
