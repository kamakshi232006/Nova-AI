import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "../styles/globals.css";
import { ThemeProvider } from "@/components/theme/theme-provider";
import { PageTransitionWrapper } from "@/components/layout/page-transition";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
  display: "swap",
});

export const metadata: Metadata = {
  title: "Nova AI — AI Knowledge Workspace",
  description:
    "Enterprise-grade AI Knowledge Workspace powered by Retrieval-Augmented Generation. Upload documents, chat with your knowledge, generate summaries, quizzes, and flashcards.",
  keywords: [
    "AI",
    "RAG",
    "Knowledge Base",
    "Enterprise AI",
    "Document AI",
    "Nova AI",
    "LangChain",
    "Gemini",
  ],
  authors: [{ name: "Nova AI Team" }],
  openGraph: {
    title: "Nova AI — AI Knowledge Workspace",
    description:
      "Enterprise-grade AI Knowledge Workspace powered by Retrieval-Augmented Generation.",
    url: "https://nexusai.dev",
    siteName: "Nova AI",
    type: "website",
    locale: "en_US",
  },
  twitter: {
    card: "summary_large_image",
    title: "Nova AI — AI Knowledge Workspace",
    description:
      "Enterprise-grade AI Knowledge Workspace powered by Retrieval-Augmented Generation.",
  },
  icons: {
    icon: "/icon.svg",
  },
  metadataBase: new URL("https://nexusai.dev"),
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html
      lang="en"
      data-theme="black"
      data-scroll-behavior="smooth"
      className={`${inter.variable} dark`}
      suppressHydrationWarning
    >
      <head>
        <script
          dangerouslySetInnerHTML={{
            __html: `(function(){try{var s=localStorage.getItem('nexus-theme');var t=(s==='light'||s==='black')?s:'black';document.documentElement.setAttribute('data-theme',t);if(t==='black'){document.documentElement.classList.add('dark');}else{document.documentElement.classList.remove('dark');}}catch(e){document.documentElement.setAttribute('data-theme','black');document.documentElement.classList.add('dark');}})();`,
          }}
        />
      </head>
      <body className="min-h-screen font-sans bg-background text-foreground antialiased">
        <ThemeProvider>
          <PageTransitionWrapper>{children}</PageTransitionWrapper>
        </ThemeProvider>
      </body>
    </html>
  );
}
