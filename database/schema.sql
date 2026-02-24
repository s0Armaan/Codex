-- PostgreSQL schema for Academic OS (Feature 1)
CREATE TABLE IF NOT EXISTS uploaded_lectures (
  id SERIAL PRIMARY KEY,
  file_name VARCHAR(255) NOT NULL,
  file_path TEXT NOT NULL,
  status VARCHAR(50) NOT NULL DEFAULT 'uploaded',
  error_message TEXT,
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS slide_summaries (
  id SERIAL PRIMARY KEY,
  lecture_id INTEGER NOT NULL REFERENCES uploaded_lectures(id) ON DELETE CASCADE,
  slide_number INTEGER NOT NULL,
  subtopic TEXT NOT NULL,
  clean_explanation TEXT NOT NULL,
  key_formulas JSONB NOT NULL DEFAULT '[]'::jsonb,
  key_definitions JSONB NOT NULL DEFAULT '[]'::jsonb
);

CREATE TABLE IF NOT EXISTS practice_questions (
  id SERIAL PRIMARY KEY,
  slide_summary_id INTEGER NOT NULL REFERENCES slide_summaries(id) ON DELETE CASCADE,
  difficulty VARCHAR(20) NOT NULL,
  question TEXT NOT NULL
);
