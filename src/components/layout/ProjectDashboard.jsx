import React from 'react';
import { Plus, Folder, Clock, ChevronRight } from 'lucide-react';
import useStore from '../../store/useStore';

const ProjectDashboard = () => {
  const { projects, createProject, selectProject } = useStore();

  const handleCreateProject = () => {
    const name = prompt('Enter project name:', `XAI Project #${(projects || []).length + 1}`);
    if (name) {
      createProject(name);
    }
  };

  return (
    <div className="min-h-screen w-full bg-[#0A0A0E] text-gray-300 p-12 overflow-y-auto">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="mb-12">
          <h1 className="text-4xl font-bold text-white mb-2 tracking-tight">NEXUS XAI IDE</h1>
          <p className="text-gray-500 font-mono text-sm tracking-widest uppercase">Select or create a workspace to begin trace analysis</p>
        </div>

        {/* Project Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {/* Create New Project Card */}
          <div 
            onClick={handleCreateProject}
            className="group cursor-pointer border border-dashed border-white/10 rounded-2xl p-8 flex flex-col items-center justify-center space-y-4 hover:border-emerald-500/50 hover:bg-emerald-500/[0.02] transition-all duration-300 min-h-[220px]"
          >
            <div className="w-12 h-12 rounded-full bg-white/[0.03] border border-white/10 flex items-center justify-center group-hover:scale-110 group-hover:bg-emerald-500/10 group-hover:border-emerald-500/50 transition-all duration-300">
              <Plus className="w-6 h-6 text-gray-400 group-hover:text-emerald-400" />
            </div>
            <div className="text-center">
              <div className="text-white font-semibold mb-1">Create New Project</div>
              <p className="text-gray-500 text-xs font-mono uppercase tracking-widest">Initialize fresh environment</p>
            </div>
          </div>

          {/* Existing Projects */}
          {projects?.map((project) => (
            <div 
              key={project.id}
              onClick={() => selectProject(project.id)}
              className="group cursor-pointer glass-panel border border-white/[0.05] rounded-2xl p-8 hover:border-blue-500/30 hover:bg-white/[0.04] transition-all duration-300 flex flex-col justify-between min-h-[220px]"
            >
              <div className="flex justify-between items-start mb-6">
                <div className="w-10 h-10 rounded-xl bg-blue-500/10 border border-blue-500/20 flex items-center justify-center">
                  <Folder className="w-5 h-5 text-blue-400" />
                </div>
                <ChevronRight className="w-5 h-5 text-gray-700 group-hover:text-blue-400 group-hover:translate-x-1 transition-all" />
              </div>
              
              <div>
                <h3 className="text-xl font-bold text-white mb-4 group-hover:text-blue-100 transition-colors">{project.name}</h3>
                
                <div className="flex items-center space-x-4 text-[10px] font-mono uppercase tracking-widest text-gray-500 border-t border-white/[0.05] pt-4">
                  <div className="flex items-center">
                    <Clock className="w-3 h-3 mr-1.5" />
                    {new Date(project.createdAt).toLocaleDateString()}
                  </div>
                  <div className="flex items-center">
                    <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 mr-1.5 shadow-[0_0_8px_#10b981]"></span>
                    Active
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Background Glow */}
      <div className="fixed top-0 right-0 w-[500px] h-[500px] bg-blue-500/5 rounded-full blur-[120px] pointer-events-none -z-10"></div>
      <div className="fixed bottom-0 left-0 w-[400px] h-[400px] bg-emerald-500/5 rounded-full blur-[100px] pointer-events-none -z-10"></div>
    </div>
  );
};

export default ProjectDashboard;
