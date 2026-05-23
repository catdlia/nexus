import React, { useState, useRef, useEffect } from 'react'
import { Send, Copy, Check, PlayCircle } from 'lucide-react'
import useStore from '../../store/useStore'
import { clsx } from 'clsx'
import { marked } from 'marked'
import DOMPurify from 'dompurify'

const CopilotPanel = () => {
  const { messages, sendMessage, isThinking, syncYamlToGraph } = useStore()
  const [input, setInput] = useState('')
  const [copiedId, setCopiedId] = useState(null)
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

  const copyToClipboard = (text, id) => {
    navigator.clipboard.writeText(text)
    setCopiedId(id)
    setTimeout(() => setCopiedId(null), 2000)
  }

  const extractAndApplyYaml = (text) => {
    const match = text.match(/```yaml\s*([\s\S]*?)\s*```/)
    if (match && match[1]) {
      syncYamlToGraph(match[1])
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
      <div ref={historyRef} className="flex-1 overflow-y-auto p-4 space-y-6 scrollbar-thin scrollbar-thumb-white/10">
        {messages.map((msg, idx) => {
          const hasYaml = msg.role === 'model' && msg.text.includes('```yaml')
          return (
            <div key={idx} className={clsx("flex flex-col group", msg.role === 'user' ? "items-end" : "items-start")}>
              <div className={clsx("flex items-center space-x-2 text-[10px] text-gray-500 mb-1", msg.role === 'user' ? "flex-row-reverse space-x-reverse pr-1" : "pl-1")}>
                <span>{msg.role === 'user' ? 'YOU' : 'COPILOT'}</span>
                {msg.role === 'model' && (
                  <button 
                    onClick={() => copyToClipboard(msg.text, idx)}
                    className="opacity-0 group-hover:opacity-100 transition-opacity p-1 hover:text-[#3b82f6]"
                  >
                    {copiedId === idx ? <Check className="w-3 h-3 text-green-500" /> : <Copy className="w-3 h-3" />}
                  </button>
                )}
              </div>
              <div className={clsx(
                "max-w-[95%] rounded-xl p-3.5 text-[13px] shadow-lg backdrop-blur-md border markdown-body",
                msg.role === 'user' ? "bg-white/[0.05] border-white/10 text-white rounded-tr-sm" : "bg-[#3b82f6]/10 border-[#3b82f6]/20 text-blue-50 rounded-tl-sm"
              )}>
                <div 
                  dangerouslySetInnerHTML={{ 
                    __html: DOMPurify.sanitize(marked.parse(msg.text)) 
                  }} 
                />
                
                {hasYaml && (
                  <button 
                    onClick={() => extractAndApplyYaml(msg.text)}
                    className="mt-4 w-full flex items-center justify-center space-x-2 bg-[#3b82f6]/20 hover:bg-[#3b82f6]/40 border border-[#3b82f6]/30 py-2 px-3 rounded-lg text-[11px] font-bold text-[#3b82f6] transition-all group/btn"
                  >
                    <PlayCircle className="w-4 h-4 group-hover/btn:scale-110 transition-transform" />
                    <span>➡️ Застосувати Граф на Canvas</span>
                  </button>
                )}
              </div>
            </div>
          )
        })}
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
            placeholder="Запитайте щось або попросіть згенерувати агентний граф..."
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
      
      <style>{`
        .markdown-body h1, .markdown-body h2, .markdown-body h3 { font-weight: bold; margin-bottom: 0.5rem; color: #fff; }
        .markdown-body p { margin-bottom: 0.75rem; line-height: 1.6; }
        .markdown-body pre { background: rgba(0,0,0,0.3); padding: 0.75rem; border-radius: 0.5rem; border: 1px solid rgba(255,255,255,0.1); overflow-x: auto; margin-bottom: 0.75rem; }
        .markdown-body code { font-family: monospace; color: #60a5fa; }
        .markdown-body ul, .markdown-body ol { margin-left: 1.25rem; margin-bottom: 0.75rem; list-style-type: disc; }
        .markdown-body strong { color: #fff; font-weight: 800; }
      `}</style>
    </div>
  )
}

export default CopilotPanel
