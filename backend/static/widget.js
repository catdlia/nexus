// Standalone JS (NO React, NO dependencies) that renders a chat widget
(function() {
    const agentId = document.currentScript.getAttribute('data-agent');
    const apiKey = document.currentScript.getAttribute('data-key');
    // Using absolute URL for demo, in production it would be the domain of the NEXUS platform
    const apiEndpoint = 'http://localhost:8000/api/v1/agent/' + agentId + '/chat';

    // Create widget elements
    const container = document.createElement('div');
    container.id = 'nexus-widget-container';
    container.style.cssText = 'position:fixed;bottom:20px;right:20px;z-index:9999;font-family:sans-serif;';
    
    const button = document.createElement('div');
    button.innerHTML = '💬';
    button.style.cssText = 'width:60px;height:60px;background:#3b82f6;border-radius:50%;display:flex;align-items:center;justify-content:center;color:white;font-size:30px;cursor:pointer;box-shadow:0 5px 15px rgba(0,0,0,0.3);transition: transform 0.2s;';
    button.onmouseover = () => button.style.transform = 'scale(1.1)';
    button.onmouseout = () => button.style.transform = 'scale(1)';
    
    const chatWindow = document.createElement('div');
    chatWindow.style.cssText = 'display:none;width:350px;height:500px;background:#0f172a;border:1px solid #334155;border-radius:12px;flex-direction:column;overflow:hidden;box-shadow:0 10px 25px rgba(0,0,0,0.5);margin-bottom:15px;';
    
    chatWindow.innerHTML = `
        <div style="background:#1e293b;padding:15px;font-weight:bold;color:white;border-bottom:1px solid #334155;display:flex;justify-content:space-between;align-items:center;">
            <span>NEXUS AGENT</span>
            <span id="nexus-close" style="cursor:pointer;opacity:0.5;font-size:20px;">✕</span>
        </div>
        <div id="nexus-messages" style="flex:1;overflow-y:auto;padding:15px;color:#e2e8f0;font-size:14px;background:rgba(0,0,0,0.2);"></div>
        <div style="padding:15px;background:#1e293b;display:flex;gap:10px;">
            <input id="nexus-input" style="flex:1;background:#0f172a;border:1px solid #334155;border-radius:6px;padding:8px;color:white;outline:none;" placeholder="Type a message...">
            <button id="nexus-send" style="background:#3b82f6;border:none;border-radius:6px;padding:0 15px;color:white;cursor:pointer;font-weight:bold;">Send</button>
        </div>
    `;
    
    container.appendChild(chatWindow);
    container.appendChild(button);
    document.body.appendChild(container);
    
    const messagesDiv = chatWindow.querySelector('#nexus-messages');
    const input = chatWindow.querySelector('#nexus-input');
    const sendBtn = chatWindow.querySelector('#nexus-send');
    const closeBtn = chatWindow.querySelector('#nexus-close');
    
    button.onclick = () => {
        chatWindow.style.display = chatWindow.style.display === 'none' ? 'flex' : 'none';
        if (chatWindow.style.display === 'flex') input.focus();
    };
    
    closeBtn.onclick = () => {
        chatWindow.style.display = 'none';
    };
    
    async function sendMessage() {
        const text = input.value.trim();
        if (!text) return;
        
        appendMessage('user', text);
        input.value = '';
        
        try {
            const res = await fetch(apiEndpoint, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message: text, context_file: "", context_content: "", history: [] })
            });
            const data = await res.json();
            appendMessage('model', data.text || 'Error: No response');
        } catch (e) {
            appendMessage('model', 'Error: Connection failed');
        }
    }
    
    function appendMessage(role, text) {
        const msg = document.createElement('div');
        msg.style.marginBottom = '12px';
        msg.style.color = role === 'user' ? '#94a3b8' : '#3b82f6';
        msg.innerHTML = `<strong style="font-size:12px;">${role === 'user' ? 'YOU' : 'NEXUS'}</strong> <div style="margin-top:4px;background:${role === 'user' ? 'rgba(255,255,255,0.05)' : 'rgba(59,130,246,0.1)'};padding:8px;border-radius:8px;">${text}</div>`;
        messagesDiv.appendChild(msg);
        messagesDiv.scrollTop = messagesDiv.scrollHeight;
    }
    
    sendBtn.onclick = sendMessage;
    input.onkeypress = (e) => { if(e.key === 'Enter') sendMessage(); };

    // Initial message
    appendMessage('model', 'Hello! I am your custom NEXUS agent. How can I help you today?');
})();
