/**
 * Shared TypeScript types matching NexusAI backend API response models.
 */

export interface DocumentPage {
  page_number?: number | null;
  text: string;
}

export interface ConversationSummary {
  conversation_id: string;
  title: string;
  updated_at: string;
  message_count: number;
}

export interface ConversationRecord extends ConversationSummary {
  messages: object[];
}

export interface ConversationListResponse {
  conversations: ConversationSummary[];
  total: number;
}

export interface IngestedDocumentSummary {
  document_id: string;
  filename: string;
  file_type: string;
  file_size: number;
  page_count: number;
  character_count: number;
  created_at?: string | null;
  is_indexed?: boolean;
  processing_status?: "uploaded" | "indexing" | "indexed" | "failed" | string;
  chunks_created?: number;
  embeddings_created?: number;
  indexed_at?: string | null;
}

export interface IngestedDocument extends IngestedDocumentSummary {
  mime_type: string;
  pages: DocumentPage[];
  metadata: Record<string, unknown>;
}

export interface UploadResponse {
  success: boolean;
  document: IngestedDocumentSummary;
  status: string;
  replaced_document_id?: string | null;
  replaced_document_filename?: string | null;
}

export interface DocumentListResponse {
  documents: IngestedDocumentSummary[];
  total: number;
}

export interface DocumentDeleteResponse {
  success: boolean;
  document_id: string;
  message: string;
}

export interface IndexingResponse {
  document_id: string;
  chunks_created: number;
  embeddings_created: number;
  indexed: boolean;
}

export interface IndexRebuildResponse {
  documents_reindexed: number;
  chunks_created: number;
  dimension: number;
}

export interface AskRequest {
  question: string;
  top_k?: number;
}

export interface AskSource {
  chunk_id: string;
  document_id: string;
  filename: string;
  page_number?: number | null;
  score: number;
  metadata?: Record<string, unknown>;
  text_snippet?: string;
}

export interface AskResponse {
  question: string;
  answer: string;
  sources: AskSource[];
  retrieved_chunks: number;
  grounded: boolean;
}

export interface ApiError {
  detail: string;
}
