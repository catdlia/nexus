import React, { useCallback, useRef } from 'react'
import Editor from '@monaco-editor/react'
import useStore from '../../store/useStore'

const MonacoWrapper = () => {
  const { activeFilePath, fileContent, setFileContentLocally, updateActiveFile, syncYamlToGraph } = useStore()
  const timerRef = useRef(null)

  const handleEditorChange = useCallback((value) => {
    if (!activeFilePath) return;
    
    setFileContentLocally(value);
    
    if (timerRef.current) clearTimeout(timerRef.current)
    timerRef.current = setTimeout(() => {
      updateActiveFile(value);
      if (activeFilePath.endsWith('.yaml') || activeFilePath.endsWith('.yml')) {
        syncYamlToGraph(value)
      }
    }, 1000)
  }, [activeFilePath, setFileContentLocally, updateActiveFile, syncYamlToGraph])

  if (!activeFilePath) return null;

  const language = activeFilePath.endsWith('.py') ? 'python' : 
                   (activeFilePath.endsWith('.yaml') || activeFilePath.endsWith('.yml')) ? 'yaml' : 
                   activeFilePath.endsWith('.js') ? 'javascript' : 'plaintext'

  return (
    <div className="w-full h-full">
      <Editor
        height="100%"
        language={language}
        theme="vs-dark"
        value={fileContent}
        onChange={handleEditorChange}
        options={{
          minimap: { enabled: false },
          fontSize: 14,
          backgroundColor: '#0A0A0E',
          padding: { top: 20 },
          fontFamily: 'JetBrains Mono, Menlo, Monaco, Consolas, "Courier New", monospace',
        }}
        onMount={(editor, monaco) => {
          monaco.editor.defineTheme('nexus-dark', {
            base: 'vs-dark',
            inherit: true,
            rules: [],
            colors: {
              'editor.background': '#0A0A0E',
            }
          })
          monaco.editor.setTheme('nexus-dark')
          
          editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.KeyS, () => {
             const value = editor.getValue()
             updateActiveFile(value);
             if (activeFilePath.endsWith('.yaml') || activeFilePath.endsWith('.yml')) {
                syncYamlToGraph(value)
             }
          });
        }}
      />
    </div>
  )
}

export default MonacoWrapper
