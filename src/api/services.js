import apiClient from './client';

export const WorkspaceAPI = {
  getTree: async () => {
    const response = await apiClient.get('/workspace/tree');
    return response.data;
  },
  getFile: async (path) => {
    const response = await apiClient.get(`/workspace/file`, { params: { path } });
    return response.data;
  },
  updateFile: async (path, content) => {
    const response = await apiClient.put('/workspace/file', { path, content });
    return response.data;
  },
  createFile: async (path, is_folder) => {
    // Assuming the backend expects path and a boolean indicating if it's a folder
    const response = await apiClient.post('/workspace/file', { path, is_folder });
    return response.data;
  },
  deleteFile: async (path) => {
    const response = await apiClient.delete('/workspace/file', { params: { path } });
    return response.data;
  }
};

export const CopilotAPI = {
  chat: async (message, context_file, context_content, history = []) => {
    const response = await apiClient.post('/copilot/chat', {
      message,
      context_file,
      context_content,
      history
    });
    return response.data;
  },
  getTools: async () => {
    const response = await apiClient.get('/tools');
    return response.data;
  }
};

export const WorkflowAPI = {
  execute: async (config_path) => {
    const response = await apiClient.post('/workflow/execute', { config_path });
    return response.data;
  },
  getStatus: async (job_id) => {
    const response = await apiClient.get(`/workflow/status/${job_id}`);
    return response.data;
  }
};
