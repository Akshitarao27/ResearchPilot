import { useEffect, useState } from "react";
import ReactMarkdown from "react-markdown";
import axios from "axios";
import {
  LayoutDashboard,
  Files,
  MessageSquare,
  Plus,
  ArrowUpRight,
  FileText,
  Sparkles,
  Send,
  LoaderCircle,
  BookOpen,
  Menu,
  X,
  ChevronRight,
  BrainCircuit,
  PanelLeftClose,
  PanelLeftOpen,
  Upload,
  CheckCircle2,
  AlertCircle,
  Trash2,
} from "lucide-react";

import { askResearchQuestion } from "./services/research";

const API_BASE_URL = "http://127.0.0.1:8000";

function App() {
  const [activePage, setActivePage] = useState("dashboard");
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [researchResult, setResearchResult] = useState(null);
  const [chatSessions, setChatSessions] = useState(() => {
    try {
      const savedSessions = localStorage.getItem("researchpilot_sessions") || localStorage.getItem("researchpilot_chat");
      return savedSessions ? JSON.parse(savedSessions) : [];
    } catch {
      return [];
    }
  });
  const [activeChatId, setActiveChatId] = useState(() => {
    try {
      const savedSessions = JSON.parse(localStorage.getItem("researchpilot_sessions") || localStorage.getItem("researchpilot_chat") || "[]");
      return savedSessions[0]?.id || null;
    } catch {
      return null;
    }
  });
  const [chatMessages, setChatMessages] = useState(() => {
    try {
      const savedSessions = JSON.parse(localStorage.getItem("researchpilot_sessions") || localStorage.getItem("researchpilot_chat") || "[]");
      return savedSessions[0]?.messages || [];
    } catch {
      return [];
    }
  });

  useEffect(() => {
    localStorage.setItem("researchpilot_sessions", JSON.stringify(chatSessions));
  }, [chatSessions]);

  useEffect(() => {
    const activeSession = chatSessions.find((session) => session.id === activeChatId);
    if (activeSession) setChatMessages(activeSession.messages || []);
  }, [activeChatId, chatSessions]);

  const [error, setError] = useState("");
  const [questionsAsked, setQuestionsAsked] = useState(0);

  const [documentId, setDocumentId] = useState("");
  const [documents, setDocuments] = useState([]);
  const [uploading, setUploading] = useState(false);
  const [uploadMessage, setUploadMessage] = useState("");
  const [uploadError, setUploadError] = useState("");

  // Load saved documents from the backend when the app opens
  useEffect(() => {
    const loadDocuments = async () => {
      try {
        const response = await axios.get(`${API_BASE_URL}/api/documents/`);
        const savedDocuments = response.data.map((doc) => ({
          id: doc.document_id,
          name: doc.filename,
          pages: doc.total_pages,
          chunks: doc.total_chunks,
        }));

        setDocuments(savedDocuments);
        if (savedDocuments.length > 0) {
          setDocumentId((currentId) =>
            savedDocuments.some((doc) => doc.id === currentId)
              ? currentId
              : savedDocuments[0].id
          );
        }
      } catch (err) {
        setUploadError("Unable to load saved documents. Please check your backend.");
      }
    };

    loadDocuments();
  }, []);

  const handleDeleteDocument = async (document) => {
    const confirmed = window.confirm(
      `Delete \"${document.name}\"? This will remove the PDF and its indexed data.`
    );
    if (!confirmed) return;

    try {
      await axios.delete(`${API_BASE_URL}/api/documents/${document.id}`);
      setDocuments((previous) => previous.filter((doc) => doc.id !== document.id));

      if (documentId === document.id) {
        setDocumentId("");
        setResearchResult(null);
        setQuestion("");
      }
     setChatSessions((previous) =>
  previous
    .map((session) => ({
      ...session,
      messages: session.messages.filter(
        (message) => message.documentId !== document.id
      ),
    }))
    .filter((session) => session.messages.length > 0)
);

if (activeChatId) {
  const activeSession = chatSessions.find(
    (session) => session.id === activeChatId
  );

  if (
    activeSession &&
    activeSession.messages.some(
      (message) => message.documentId === document.id
    )
  ) {
    setChatMessages([]);
    setActiveChatId(null);
    setResearchResult(null);
    setQuestion("");
  }
}
      setUploadMessage(`${document.name} deleted successfully.`);
      setUploadError("");
    } catch (err) {
      setUploadError(
        err.response?.data?.detail || "Document deletion failed. Please check your backend."
      );
    }
  };

  const handleUpload = async (event) => {
    const file = event.target.files?.[0];

    if (!file) return;

    if (!file.name.toLowerCase().endsWith(".pdf")) {
      setUploadError("Please upload a PDF file.");
      event.target.value = "";
      return;
    }

    if (file.size > 20 * 1024 * 1024) {
      setUploadError("PDF size cannot exceed 20 MB.");
      event.target.value = "";
      return;
    }

    setUploading(true);
    setUploadError("");
    setUploadMessage("");

    try {
      const formData = new FormData();
      formData.append("file", file);

      const response = await axios.post(
        `${API_BASE_URL}/api/documents/upload`,
        formData
      );

      const uploadedDocument = {
        id: response.data.document_id,
        name: response.data.filename,
        pages: response.data.total_pages,
        chunks: response.data.total_chunks,
      };

      setDocuments((previous) => [
        uploadedDocument,
        ...previous,
      ]);

      setDocumentId(uploadedDocument.id);
      setUploadMessage(
        `${file.name} uploaded and indexed successfully.`
      );

      setActivePage("documents");
      setResearchResult(null);
    } catch (err) {
      setUploadError(
        err.response?.data?.detail ||
          "Document upload failed. Please check your backend."
      );
    } finally {
      setUploading(false);
      event.target.value = "";
    }
  };
const createNewChat = () => {
  const newChat = {
    id: Date.now().toString(),
    title: "New Research",
    messages: [],
  };
  setChatSessions((previous) => [newChat, ...previous]);
  setActiveChatId(newChat.id);
  setChatMessages([]);
  setResearchResult(null);
  setQuestion("");
  setError("");
  setActivePage("research");
  setMobileMenuOpen(false);
};

const handleResearch = async (event) => {
  event.preventDefault();
  if (!question.trim()) return setError("Please enter a research question.");
  if (!documentId) return setError("Please upload and select a document first.");

  setLoading(true);
  setError("");
  setResearchResult(null);
  const currentQuestion = question.trim();

  try {
    const result = await askResearchQuestion(
      currentQuestion,
      documentId,
      chatMessages.map((message) => ({
        question: message.question,
        answer: message.answer?.answer || message.answer || "",
      }))
    );

    const newMessage = { question: currentQuestion, answer: result, documentId };
    let sessionId = activeChatId;
    if (!sessionId) {
      sessionId = Date.now().toString();
      setActiveChatId(sessionId);
    }

    setChatMessages((previous) => [...previous, newMessage]);
    setChatSessions((previous) => {
      const existing = previous.find((session) => session.id === sessionId);
      if (existing) {
        return previous.map((session) => session.id === sessionId
          ? { ...session, title: session.messages.length === 0 ? currentQuestion.slice(0, 40) : session.title, messages: [...session.messages, newMessage] }
          : session);
      }
      return [{ id: sessionId, title: currentQuestion.slice(0, 40), messages: [newMessage] }, ...previous];
    });
    setResearchResult(result);
    setQuestion("");
    setQuestionsAsked((previous) => previous + 1);
  } catch (err) {
    setError(err.response?.data?.detail || "Unable to get an answer. Please check your backend connection.");
  } finally {
    setLoading(false);
  }
};

  const startNewResearch = () => createNewChat();

  const deleteChat = (chatId) => {
    setChatSessions((previous) => previous.filter((session) => session.id !== chatId));
    if (activeChatId === chatId) {
      const remaining = chatSessions.filter((session) => session.id !== chatId);
      setActiveChatId(remaining[0]?.id || null);
      setChatMessages(remaining[0]?.messages || []);
      setResearchResult(null);
      setQuestion("");
    }
  };

  const navigation = [
    { id: "dashboard", label: "Dashboard", icon: LayoutDashboard },
    { id: "documents", label: "Documents", icon: Files },
    { id: "research", label: "AI Research", icon: MessageSquare },
  ];

  const pageTitles = {
    dashboard: "Dashboard",
    documents: "Documents",
    research: "AI Research",
  };

  const totalDocuments = documents.length;

  return (
    <div className="min-h-screen w-full overflow-x-hidden bg-[#080B14] text-slate-100">

      {/* Mobile Header */}
      <header className="sticky top-0 z-40 flex items-center justify-between border-b border-white/[0.06] bg-[#080B14]/95 px-4 py-3 backdrop-blur-xl lg:hidden">
        <div className="flex items-center gap-3">
          <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-violet-600">
            <BrainCircuit size={20} />
          </div>

          <span className="break-words text-lg font-semibold">
            Research<span className="text-violet-400">Pilot</span>
          </span>
        </div>

        <button
          onClick={() => setMobileMenuOpen((previous) => !previous)}
          className="rounded-xl border border-white/10 p-2 hover:bg-white/5"
          aria-label="Toggle sidebar"
        >
          {mobileMenuOpen ? <X size={20} /> : <Menu size={20} />}
        </button>
      </header>

      <div className="flex min-h-screen w-full min-w-0">

        {/* Sidebar */}
        <aside
          className={`
            fixed inset-y-0 left-0 z-50 flex flex-col
            border-r border-white/[0.06] bg-[#0B0F19]
            transition-all duration-300
            lg:sticky lg:top-0 lg:h-screen lg:translate-x-0
            ${
              mobileMenuOpen
                ? "translate-x-0 w-[280px]"
                : "-translate-x-full lg:translate-x-0"
            }
            ${
              sidebarCollapsed
                ? "lg:w-[76px]"
                : "lg:w-[260px]"
            }
          `}
        >

          {/* Brand */}
          <div className="flex h-[76px] shrink-0 items-center justify-between border-b border-white/[0.06] px-4">

            <div className="flex items-center gap-3 overflow-hidden">
              <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-violet-600">
                <BrainCircuit size={21} />
              </div>

              {!sidebarCollapsed && (
                <div className="min-w-0">
                  <h1 className="font-semibold tracking-tight">
                    Research<span className="text-violet-400">Pilot</span>
                  </h1>

                  <p className="text-[11px] text-slate-500">
                    AI research workspace
                  </p>
                </div>
              )}
            </div>

            <button
              onClick={() => setMobileMenuOpen(false)}
              className="text-slate-400 hover:text-white lg:hidden"
              aria-label="Close sidebar"
            >
              <X size={20} />
            </button>
          </div>

          {/* Navigation */}
          <div className="flex-1 overflow-y-auto px-3 py-6">

            {!sidebarCollapsed && (
              <p className="mb-3 px-3 text-[11px] font-semibold uppercase tracking-[0.16em] text-slate-500">
                Workspace
              </p>
            )}

            <nav className="space-y-1">
              {navigation.map((item) => {
                const Icon = item.icon;
                const active = activePage === item.id;

                return (
                  <button
                    key={item.id}
                    onClick={() => {
                      setActivePage(item.id);
                      setMobileMenuOpen(false);
                    }}
                    title={sidebarCollapsed ? item.label : undefined}
                    className={`
                      flex w-full items-center gap-3 rounded-xl
                      px-3 py-3 text-sm transition-all
                      ${
                        active
                          ? "border border-violet-500/15 bg-violet-500/10 text-violet-300"
                          : "text-slate-400 hover:bg-white/[0.04] hover:text-white"
                      }
                      ${sidebarCollapsed ? "lg:justify-center" : ""}
                    `}
                  >
                    <Icon size={19} className="shrink-0" />

                    {!sidebarCollapsed && (
                      <span>{item.label}</span>
                    )}

                    {!sidebarCollapsed && active && (
                      <span className="ml-auto h-1.5 w-1.5 rounded-full bg-violet-400" />
                    )}
                  </button>
                );
              })}
            </nav>

            {!sidebarCollapsed && chatSessions.length > 0 && (
              <div className="mt-7">
                <div className="mb-3 flex items-center justify-between px-3">
                  <p className="text-[11px] font-semibold uppercase tracking-[0.16em] text-slate-500">Chat History</p>
                </div>
                <div className="space-y-1">
                  {chatSessions.map((session) => (
                    <div key={session.id} className="group flex items-center gap-1">
                      <button type="button" onClick={() => { setActiveChatId(session.id); setChatMessages(session.messages || []); setResearchResult(null); setQuestion(""); setError(""); setActivePage("research"); setMobileMenuOpen(false); }} className={`min-w-0 flex-1 truncate rounded-xl px-3 py-2.5 text-left text-xs transition ${activeChatId === session.id ? "bg-violet-500/10 text-violet-300" : "text-slate-400 hover:bg-white/[0.04] hover:text-white"}`} title={session.title}>
                        <MessageSquare size={14} className="mr-2 inline-block" />{session.title || "Untitled Chat"}
                      </button>
                      <button type="button" onClick={() => deleteChat(session.id)} title="Delete chat" className="rounded-lg p-2 text-slate-600 hover:bg-red-500/10 hover:text-red-300"><Trash2 size={14}/></button>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>

          {/* Sidebar Footer */}
          {!sidebarCollapsed && (
            <div className="shrink-0 border-t border-white/[0.06] p-4">
              <div className="rounded-2xl border border-violet-500/10 bg-gradient-to-br from-violet-500/[0.08] to-transparent p-4">
                <div className="flex items-center gap-2 text-violet-300">
                  <Sparkles size={16} />
                  <span className="text-sm font-medium">
                    Research with AI
                  </span>
                </div>

                <p className="mt-2 text-xs leading-5 text-slate-500">
                  Turn documents into meaningful insights.
                </p>

                <button
                  onClick={startNewResearch}
                  className="mt-3 flex items-center gap-2 text-xs font-medium text-violet-300 hover:text-violet-200"
                >
                  Start researching
                  <ArrowUpRight size={14} />
                </button>
              </div>
            </div>
          )}
        </aside>

        {/* Mobile Backdrop */}
        {mobileMenuOpen && (
          <div
            className="fixed inset-0 z-40 bg-black/60 lg:hidden"
            onClick={() => setMobileMenuOpen(false)}
          />
        )}

        {/* Main */}
        <main className="min-w-0 flex-1">

          {/* Topbar */}
          <div className="sticky top-0 z-20 hidden h-[76px] items-center justify-between border-b border-white/[0.06] bg-[#080B14]/90 px-6 backdrop-blur-xl lg:flex xl:px-10">

            <div className="flex items-center gap-4">

              <button
                onClick={() =>
                  setSidebarCollapsed((previous) => !previous)
                }
                className="rounded-xl border border-white/[0.07] p-2 text-slate-400 transition-colors hover:bg-white/[0.04] hover:text-white"
                title={
                  sidebarCollapsed
                    ? "Expand sidebar"
                    : "Collapse sidebar"
                }
              >
                {sidebarCollapsed ? (
                  <PanelLeftOpen size={19} />
                ) : (
                  <PanelLeftClose size={19} />
                )}
              </button>

              <div className="flex items-center gap-2 text-sm text-slate-500">
                Workspace
                <ChevronRight size={15} />
                <span className="text-slate-200">
                  {pageTitles[activePage]}
                </span>
              </div>
            </div>

            <button
              onClick={startNewResearch}
              className="inline-flex items-center justify-center gap-2 rounded-xl bg-violet-600 px-4 py-2.5 text-sm font-medium transition-all hover:bg-violet-500"
            >
              <Plus size={17} />
              New Research
            </button>
          </div>

          {/* Content */}
          <div className="mx-auto w-full min-w-0 max-w-[1440px] px-4 py-6 sm:px-6 sm:py-8 lg:px-8 xl:px-10">

            {/* Dashboard */}
            {activePage === "dashboard" && (
              <>

                <div className="mb-8">
                  <p className="mb-2 text-sm text-violet-400">
                    Your workspace
                  </p>

                  <h2 className="text-2xl font-semibold tracking-tight sm:text-3xl">
                    Research Dashboard
                  </h2>

                  <p className="mt-2 max-w-lg text-sm leading-6 text-slate-400">
                    Explore documents, ask questions and uncover insights with AI.
                  </p>
                </div>

                {/* Hero */}
                <section className="relative mb-8 w-full min-w-0 overflow-hidden rounded-3xl border border-violet-500/10 bg-gradient-to-br from-[#17122B] via-[#111525] to-[#0D1220] p-5 sm:p-7 lg:p-9">

                  <div className="pointer-events-none absolute -right-24 -top-24 h-72 w-72 rounded-full bg-violet-600/10 blur-3xl" />

                  <div className="relative max-w-3xl">

                    <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-violet-400/20 bg-violet-500/10 px-3 py-2 text-xs font-medium text-violet-300">
                      <Sparkles size={14} />
                      Agentic Research Intelligence
                    </div>

                    <h3 className="text-3xl font-semibold leading-tight sm:text-4xl lg:text-5xl">
                      Think deeper.
                      <span className="block text-violet-300">
                        Research smarter.
                      </span>
                    </h3>

                    <p className="mt-4 max-w-xl text-sm leading-7 text-slate-400 sm:text-base">
                      Upload research documents, ask complex questions and discover evidence-backed insights through intelligent retrieval.
                    </p>

                    <button
                      onClick={() => setActivePage("documents")}
                      className="mt-7 inline-flex items-center justify-center gap-2 rounded-xl bg-white px-5 py-3 text-sm font-medium text-[#0B0F19] transition-colors hover:bg-slate-200"
                    >
                      Upload documents
                      <ArrowUpRight size={17} />
                    </button>
                  </div>
                </section>

                {/* Stats */}
                <section className="mb-8 grid min-w-0 grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">

                  {[
                    {
                      label: "Documents",
                      value: totalDocuments.toString(),
                      icon: Files,
                    },
                    {
                      label: "Research Sessions",
                      value: questionsAsked > 0 ? "1" : "0",
                      icon: MessageSquare,
                    },
                    {
                      label: "Questions Asked",
                      value: questionsAsked.toString(),
                      icon: Sparkles,
                    },
                  ].map((stat) => {
                    const Icon = stat.icon;

                    return (
                      <div
                        key={stat.label}
                        className="rounded-2xl border border-white/[0.06] bg-[#101522] p-5 sm:p-6"
                      >
                        <div className="flex items-center justify-between">
                          <div>
                            <p className="text-sm text-slate-400">
                              {stat.label}
                            </p>

                            <h3 className="mt-3 text-3xl font-semibold">
                              {stat.value}
                            </h3>
                          </div>

                          <div className="rounded-xl border border-violet-500/10 bg-violet-500/[0.08] p-3">
                            <Icon size={19} className="text-violet-300" />
                          </div>
                        </div>
                      </div>
                    );
                  })}
                </section>

                {/* Quick Research */}
                <section className="mb-8 w-full min-w-0 overflow-hidden rounded-3xl border border-white/[0.06] bg-[#101522] p-4 sm:p-6 lg:p-7">

                  <div className="mb-6 flex min-w-0 items-start gap-3 sm:gap-4">
                    <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl border border-violet-500/10 bg-violet-500/[0.08]">
                      <Sparkles size={20} className="text-violet-300" />
                    </div>

                    <div>
                      <h3 className="text-lg font-semibold">
                        Ask ResearchPilot
                      </h3>

                      <p className="mt-1 text-sm text-slate-400">
                        Ask questions about your indexed documents.
                      </p>
                    </div>
                  </div>

                  <ResearchForm
                    question={question}
                    setQuestion={setQuestion}
                    handleResearch={handleResearch}
                    loading={loading}
                    error={error}
                    documentId={documentId}
                    documents={documents}
                  />
                </section>

                {researchResult && (
                  <ResearchAnswer result={researchResult} />
                )}
              </>
            )}

            {/* Documents */}
            {activePage === "documents" && (
              <>

                <div className="mb-8">
                  <p className="mb-2 text-sm text-violet-400">
                    Knowledge Base
                  </p>

                  <h2 className="text-2xl font-semibold sm:text-3xl">
                    Documents
                  </h2>

                  <p className="mt-2 text-sm text-slate-400">
                    Upload and select documents to power your research.
                  </p>
                </div>

                {/* Upload */}
                <section className="mb-8 rounded-3xl border border-white/[0.06] bg-[#101522] p-5 sm:p-8">

                  <div className="mb-6">
                    <h3 className="text-lg font-semibold">
                      Upload a PDF
                    </h3>

                    <p className="mt-2 text-sm leading-6 text-slate-400">
                      Upload a PDF document to extract, chunk and index its contents.
                    </p>
                  </div>

                  <label className="flex cursor-pointer flex-col items-center justify-center rounded-2xl border border-dashed border-violet-500/30 bg-violet-500/[0.04] px-5 py-10 text-center transition-colors hover:bg-violet-500/[0.08] sm:py-14">

                    <div className="flex h-14 w-14 items-center justify-center rounded-2xl bg-violet-500/10">
                      <Upload size={24} className="text-violet-300" />
                    </div>

                    <p className="mt-5 text-sm font-medium">
                      Click to choose a PDF file
                    </p>

                    <p className="mt-2 text-xs text-slate-500">
                      PDF only · Maximum 20 MB
                    </p>

                    <input
                      type="file"
                      accept=".pdf,application/pdf"
                      className="hidden"
                      onChange={handleUpload}
                      disabled={uploading}
                    />
                  </label>

                  {uploading && (
                    <div className="mt-5 flex items-center gap-3 rounded-xl border border-violet-500/10 bg-violet-500/[0.05] p-4 text-sm text-violet-300">
                      <LoaderCircle size={18} className="animate-spin" />
                      Uploading and indexing your document...
                    </div>
                  )}

                  {uploadMessage && (
                    <div className="mt-5 flex items-start gap-3 rounded-xl border border-emerald-500/10 bg-emerald-500/[0.05] p-4 text-sm text-emerald-300">
                      <CheckCircle2 size={18} className="shrink-0" />
                      <span>{uploadMessage}</span>
                    </div>
                  )}

                  {uploadError && (
                    <div className="mt-5 flex items-start gap-3 rounded-xl border border-red-500/10 bg-red-500/[0.05] p-4 text-sm text-red-300">
                      <AlertCircle size={18} className="shrink-0" />
                      <span>{uploadError}</span>
                    </div>
                  )}
                </section>

                {/* Uploaded Documents */}
                <section className="rounded-3xl border border-white/[0.06] bg-[#101522] p-5 sm:p-8">

                  <div className="mb-6">
                    <h3 className="text-lg font-semibold">
                      Uploaded Documents
                    </h3>

                    <p className="mt-2 text-sm text-slate-400">
                      Select a document to use in AI Research.
                    </p>
                  </div>

                  {documents.length === 0 ? (
                    <div className="rounded-2xl border border-dashed border-white/[0.08] py-12 text-center">

                      <FileText
                        size={28}
                        className="mx-auto text-slate-500"
                      />

                      <p className="mt-4 text-sm font-medium text-slate-300">
                        No documents uploaded in this session
                      </p>

                      <p className="mt-2 text-xs text-slate-500">
                        Upload your first PDF above.
                      </p>
                    </div>
                  ) : (
                    <div className="space-y-4">

                      {documents.map((document) => {
                        const selected =
                          documentId === document.id;

                        return (
                          <div
                            key={document.id}
                            className={`flex flex-col gap-4 rounded-2xl border p-4 sm:flex-row sm:items-center sm:justify-between ${
                              selected
                                ? "border-violet-500/30 bg-violet-500/[0.05]"
                                : "border-white/[0.05] bg-[#0B0F19]"
                            }`}
                          >

                            <div className="flex min-w-0 items-start gap-4">

                              <div className="rounded-xl bg-violet-500/10 p-3">
                                <FileText
                                  size={20}
                                  className="text-violet-300"
                                />
                              </div>

                              <div className="min-w-0">
                                <p className="break-words text-sm font-medium">
                                  {document.name}
                                </p>

                                <p className="mt-2 text-xs text-slate-500">
                                  {document.pages} pages · {document.chunks} chunks
                                </p>
                              </div>
                            </div>

                            <button
                              onClick={() => {
                                setDocumentId(document.id);
                                setUploadMessage(
                                  `${document.name} selected for research.`
                                );
                                setUploadError("");
                              }}
                              className={`inline-flex w-full items-center justify-center gap-2 rounded-xl px-4 py-3 text-sm font-medium transition-all sm:w-auto ${
                                selected
                                  ? "border border-emerald-500/20 bg-emerald-500/[0.08] text-emerald-300"
                                  : "bg-violet-600 text-white hover:bg-violet-500"
                              }`}
                            >
                              {selected ? (
                                <>
                                  <CheckCircle2 size={17} />
                                  Selected
                                </>
                              ) : (
                                "Select document"
                              )}
                            </button>

                            <button
                              onClick={() => handleDeleteDocument(document)}
                              className="inline-flex w-full items-center justify-center gap-2 rounded-xl border border-red-500/20 bg-red-500/[0.06] px-4 py-3 text-sm font-medium text-red-300 transition-colors hover:bg-red-500/[0.12] sm:w-auto"
                              title="Delete document"
                            >
                              <Trash2 size={17} />
                              Delete
                            </button>
                          </div>
                        );
                      })}
                    </div>
                  )}
                </section>
              </>
            )}

            {/* AI Research */}
            {activePage === "research" && (
              <>

                <div className="mb-8 flex flex-wrap items-center justify-between gap-4">
  <div>
    <p className="mb-2 text-sm text-violet-400">
      AI Workspace
    </p>

    <h2 className="text-2xl font-semibold sm:text-3xl">
      AI Research
    </h2>

    <p className="mt-2 text-sm text-slate-400">
      Ask questions and discover insights from your documents.
    </p>
  </div>

  <button
    type="button"
    onClick={createNewChat}
    className="flex items-center gap-2 rounded-xl border border-violet-500/20 bg-violet-500/10 px-4 py-3 text-sm font-medium text-violet-300 transition hover:bg-violet-500/20"
  >
    <Plus size={18} />
    New Chat
  </button>
</div>
{/* Chat History */}
{chatSessions.length > 0 && (
  <div className="mb-6 rounded-2xl border border-white/[0.06] bg-[#101522] p-4">
    <h3 className="mb-3 text-sm font-semibold text-slate-400">Chat History</h3>
    <div className="space-y-2">
      {chatSessions.map((session) => (
        <div key={session.id} className={`flex items-center gap-2 rounded-xl border ${activeChatId === session.id ? "border-violet-500/30 bg-violet-500/[0.08]" : "border-white/[0.06]"}`}>
          <button type="button" onClick={() => { setActiveChatId(session.id); setChatMessages(session.messages || []); setResearchResult(null); setQuestion(""); setError(""); }} className="min-w-0 flex-1 truncate p-3 text-left text-sm text-slate-200 hover:bg-white/[0.04]">
            {session.title || "Untitled Chat"}
          </button>
          <button type="button" onClick={() => deleteChat(session.id)} title="Delete chat" className="mr-2 rounded-lg p-2 text-slate-500 hover:bg-red-500/10 hover:text-red-300"><Trash2 size={16}/></button>
        </div>
      ))}
    </div>
  </div>
)}
                <section className="rounded-3xl border border-white/[0.06] bg-[#101522] p-5 sm:p-8">

                  <div className="mb-7 flex items-center gap-4">
                    <div className="flex h-12 w-12 items-center justify-center rounded-2xl border border-violet-500/10 bg-violet-500/10">
                      <Sparkles size={22} className="text-violet-300" />
                    </div>

                    <div>
                      <h3 className="font-semibold">
                        Research Assistant
                      </h3>

                      <p className="mt-1 text-sm text-slate-500">
                        Powered by agentic RAG
                      </p>
                    </div>
                  </div>

                  <ResearchForm
                    question={question}
                    setQuestion={setQuestion}
                    handleResearch={handleResearch}
                    loading={loading}
                    error={error}
                    documentId={documentId}
                    documents={documents}
                  />
                </section>

               {chatMessages.length > 0 && (
  <div className="mt-8 space-y-8">
    {chatMessages.map((message, index) => (
      <div key={index} className="space-y-4">

        {/* User Question */}
        <div className="flex justify-end">
          <div className="max-w-2xl rounded-2xl bg-violet-600/20 border border-violet-500/20 px-5 py-4">
            <p className="mb-2 text-xs font-medium text-violet-300">
              You
            </p>

            <p className="text-sm leading-7 text-slate-200">
              {message.question}
            </p>
          </div>
        </div>

        {/* AI Answer */}
        <div>
          <div className="mb-3 flex items-center gap-2">
            <Sparkles size={18} className="text-violet-400" />

            <p className="text-sm font-medium text-violet-300">
              ResearchPilot
            </p>
          </div>

          <ResearchAnswer result={message.answer} />
        </div>

      </div>
    ))}
  </div>
)}
              </>
            )}
          </div>
        </main>
      </div>
    </div>
  );
}

/* Research Form */

function ResearchForm({
  question,
  setQuestion,
  handleResearch,
  loading,
  error,
  documentId,
  documents,
}) {
  const selectedDocument = documents.find(
    (document) => document.id === documentId
  );

  return (
    <>
      {selectedDocument && (
        <div className="mb-4 flex items-center gap-2 rounded-xl border border-emerald-500/10 bg-emerald-500/[0.05] px-4 py-3 text-xs text-emerald-300">
          <CheckCircle2 size={16} />
          <span className="min-w-0 break-words">
            Using: {selectedDocument.name}
          </span>
        </div>
      )}

      {!documentId && (
        <div className="mb-4 flex items-start gap-3 rounded-xl border border-amber-500/10 bg-amber-500/[0.05] p-4 text-sm text-amber-300">
          <AlertCircle size={17} className="shrink-0" />
          <span>
            Upload a PDF and select it from the Documents page before asking questions.
          </span>
        </div>
      )}

      <form onSubmit={handleResearch}>

        <textarea
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          placeholder="What would you like to explore?"
          rows={4}
          className="block w-full min-w-0 max-w-full resize-y rounded-2xl border border-white/[0.08] bg-[#0B0F19] px-4 py-4 text-sm leading-7 text-slate-200 outline-none transition-colors placeholder:text-slate-600 focus:border-violet-500/40 focus:ring-2 focus:ring-violet-500/10"
        />

        <div className="mt-4 flex min-w-0 flex-col gap-4">

          <p className="min-w-0 break-words text-xs leading-5 text-slate-500">
            ResearchPilot retrieves, evaluates and synthesizes relevant information.
          </p>

          <button
            type="submit"
            disabled={loading || !documentId}
            className="flex w-full min-w-0 max-w-full items-center justify-center gap-2 rounded-xl bg-violet-600 px-4 py-3.5 text-sm font-medium text-white transition-all hover:bg-violet-500 disabled:cursor-not-allowed disabled:opacity-40"
          >
            {loading ? (
              <>
                <LoaderCircle size={17} className="animate-spin" />
                Researching...
              </>
            ) : (
              <>
                <Send size={17} />
                Ask ResearchPilot
              </>
            )}
          </button>
        </div>
      </form>

      {error && (
        <div className="mt-4 flex min-w-0 items-start gap-3 overflow-hidden rounded-xl border border-red-500/20 bg-red-500/[0.06] p-4 text-sm text-red-300">
          <AlertCircle size={17} className="shrink-0" />
          <span>{error}</span>
        </div>
      )}
    </>
  );
}

/* Research Answer */

function ResearchAnswer({ result = {} }) {
  return (
    <section className="mb-8 rounded-3xl border border-white/[0.06] bg-[#101522] p-5 sm:p-8">

      <div className="mb-6 flex min-w-0 items-start gap-3 sm:gap-4">
        <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl border border-violet-500/10 bg-violet-500/[0.08]">
          <Sparkles size={20} className="text-violet-300" />
        </div>

        <div>
          <h3 className="text-lg font-semibold">
            Research Answer
          </h3>

          <p className="mt-1 text-sm text-slate-500">
            Synthesized from retrieved document content.
          </p>
        </div>
      </div>

      {/* Answer */}

      <div className="overflow-hidden rounded-2xl border border-white/[0.05] bg-[#0B0F19] p-5 sm:p-6">
        <div className="break-words text-sm leading-7 text-slate-300">

          <ReactMarkdown
            components={{
              h1: ({ children }) => (
                <h1 className="mb-3 mt-6 text-xl font-semibold text-white">
                  {children}
                </h1>
              ),

              h2: ({ children }) => (
                <h2 className="mb-3 mt-6 text-lg font-semibold text-white">
                  {children}
                </h2>
              ),

              h3: ({ children }) => (
                <h3 className="mb-2 mt-5 text-base font-semibold text-violet-300">
                  {children}
                </h3>
              ),

              p: ({ children }) => (
                <p className="mb-4 leading-7 text-slate-300">
                  {children}
                </p>
              ),

              ul: ({ children }) => (
                <ul className="my-4 list-disc space-y-2 pl-5 marker:text-violet-400">
                  {children}
                </ul>
              ),

              ol: ({ children }) => (
                <ol className="my-4 list-decimal space-y-2 pl-5 marker:text-violet-400">
                  {children}
                </ol>
              ),

              li: ({ children }) => (
                <li className="pl-1 leading-7 text-slate-300">
                  {children}
                </li>
              ),

              strong: ({ children }) => (
                <strong className="font-semibold text-white">
                  {children}
                </strong>
              ),

              blockquote: ({ children }) => (
                <blockquote className="my-4 border-l-2 border-violet-500 pl-4 text-slate-400">
                  {children}
                </blockquote>
              ),

              code: ({ children }) => (
                <code className="break-all rounded-md bg-white/[0.05] px-1.5 py-1 text-violet-300">
                  {children}
                </code>
              ),
            }}
          >
            {result?.answer || (typeof result === "string" ? result : "No answer available.")}
          </ReactMarkdown>
        </div>
      </div>

      {/* Status */}

      <div className="mt-5 flex flex-wrap gap-3">

        <span className="inline-flex items-center gap-2 rounded-xl border border-violet-500/10 bg-violet-500/[0.06] px-3 py-2 text-xs font-medium text-violet-300">
          <BookOpen size={14} />
          {result?.total_sources ?? result?.citations?.length ?? 0} Sources
        </span>

        <span
          className={`inline-flex items-center rounded-xl border px-3 py-2 text-xs font-medium ${
            result?.retry_performed
              ? "border-amber-500/10 bg-amber-500/[0.06] text-amber-300"
              : "border-emerald-500/10 bg-emerald-500/[0.06] text-emerald-300"
          }`}
        >
          {result?.retry_performed
            ? "Query correction performed"
            : "Retrieval successful"}
        </span>
      </div>

      {/* Citations */}

      {(result?.citations || []).length > 0 && (
        <div className="mt-8">

          <div className="mb-5">
            <h4 className="text-base font-semibold">
              Sources
            </h4>

            <p className="mt-1 text-xs text-slate-500">
              Reference material used to generate the answer.
            </p>
          </div>

          <div className="space-y-4">

            {(result?.citations || []).map((citation) => (
              <div
                key={citation.source_id}
                className="overflow-hidden rounded-2xl border border-white/[0.05] bg-[#0B0F19] p-4 sm:p-5"
              >

                <div className="flex items-start gap-3">

                  <div className="shrink-0 rounded-xl border border-violet-500/10 bg-violet-500/[0.08] p-3">
                    <FileText size={18} className="text-violet-300" />
                  </div>

                  <div className="min-w-0 flex-1">

                    <div className="flex flex-wrap items-center gap-2">

                      <span className="text-sm font-medium text-slate-200">
                        Source {citation.source_id}
                      </span>

                      <span className="rounded-lg bg-white/[0.04] px-2 py-1 text-xs text-slate-500">
                        Page {citation.page_number}
                      </span>

                      <span className="rounded-lg bg-white/[0.04] px-2 py-1 text-xs text-slate-500">
                        Chunk {citation.chunk_index}
                      </span>
                    </div>

                    <p className="mt-4 break-words text-sm leading-6 text-slate-400">
                      {citation.text}
                    </p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </section>
  );
}

export default App;

