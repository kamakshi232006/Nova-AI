import Link from "next/link";
import { Separator } from "@/components/ui/separator";
import { NexusLogo } from "@/components/ui/nexus-logo";

export function Footer() {
  return (
    <footer className="bg-background border-t border-border pt-16 pb-8">
      <div className="container mx-auto px-4">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-12 mb-12">
          <div className="md:col-span-1">
            <NexusLogo size="sm" showText className="mb-4" />
            <p className="text-xs text-text-secondary mb-6 leading-relaxed">
              Enterprise-grade AI Knowledge Workspace powered by Retrieval-Augmented Generation.
            </p>
          </div>
          
          <div>
            <h4 className="font-semibold mb-4 text-xs uppercase tracking-wider text-text-primary">Navigation</h4>
            <ul className="space-y-2.5 text-xs text-text-secondary">
              <li><Link href="/dashboard" className="hover:text-text-primary transition-colors">Dashboard</Link></li>
              <li><Link href="/documents" className="hover:text-text-primary transition-colors">Documents</Link></li>
              <li><Link href="/chat" className="hover:text-text-primary transition-colors">RAG Chat</Link></li>
              <li><Link href="#roadmap" className="hover:text-text-primary transition-colors">Roadmap</Link></li>
            </ul>
          </div>
          
          <div>
            <h4 className="font-semibold mb-4 text-xs uppercase tracking-wider text-text-primary">Technology</h4>
            <ul className="space-y-2.5 text-xs text-text-muted">
              <li><span>Google Gemini 2.5 Flash</span></li>
              <li><span>FAISS Vector Database</span></li>
              <li><span>FastAPI & Python</span></li>
              <li><span>Next.js & Tailwind CSS</span></li>
            </ul>
          </div>
          
          <div>
            <h4 className="font-semibold mb-4 text-xs uppercase tracking-wider text-text-primary">Resources</h4>
            <ul className="space-y-2.5 text-xs text-text-secondary">
              <li>
                <span>Documentation</span>
              </li>
            </ul>
          </div>
        </div>
        
        <Separator className="mb-8 border-border" />
        
        <div className="flex flex-col md:flex-row justify-between items-center gap-4 text-xs text-text-muted">
          <p>© {new Date().getFullYear()} Nova AI. Production RAG Knowledge Base.</p>
          <p className="flex items-center gap-1">
            Built for Developer & AI Workspaces
          </p>
        </div>
      </div>
    </footer>
  );
}
