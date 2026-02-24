'use client';

import { useMemo, useState } from 'react';
import { motion } from 'framer-motion';
import { BlockMath } from 'react-katex';
import 'katex/dist/katex.min.css';
import { fetchLecture, processLecture, uploadLecture } from '@/lib/api';

interface LectureData {
  id: number;
  file_name: string;
  status: string;
  summaries: {
    slide_number: number;
    subtopic: string;
    clean_explanation: string;
    key_formulas: string[];
    key_definitions: string[];
    practice_questions: { difficulty: string; question: string }[];
  }[];
}

export default function StudyAutomationPage() {
  const [file, setFile] = useState<File | null>(null);
  const [lecture, setLecture] = useState<LectureData | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const statusText = useMemo(() => lecture?.status?.toUpperCase() || 'IDLE', [lecture]);

  const onUpload = async () => {
    if (!file) return;
    setLoading(true);
    setError('');
    try {
      const uploaded = await uploadLecture(file);
      await processLecture(uploaded.id);
      setLecture(uploaded);
    } catch (e) {
      setError('Upload or process start failed. Check backend logs.');
    } finally {
      setLoading(false);
    }
  };

  const refresh = async () => {
    if (!lecture?.id) return;
    const latest = await fetchLecture(lecture.id);
    setLecture(latest);
  };

  return (
    <section className="space-y-6">
      <div>
        <h2 className="text-3xl font-semibold">Study Automation</h2>
        <p className="mt-2 text-muted">Upload lecture PDFs and generate structured study packs.</p>
      </div>

      <div className="rounded-xl border border-white/10 bg-card p-6">
        <div className="flex flex-wrap items-center gap-3">
          <input className="text-sm" type="file" accept="application/pdf" onChange={(e) => setFile(e.target.files?.[0] || null)} />
          <button className="rounded-lg bg-accent px-4 py-2 font-medium text-black" disabled={loading} onClick={onUpload}>Upload + Process</button>
          <button className="rounded-lg border border-white/20 px-4 py-2" onClick={refresh}>Refresh</button>
          <span className="text-sm text-muted">Status: {statusText}</span>
        </div>
        {error && <p className="mt-3 text-sm text-red-300">{error}</p>}
      </div>

      <div className="grid gap-4">
        {lecture?.summaries?.map((slide, i) => (
          <motion.article
            key={slide.slide_number}
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: i * 0.04 }}
            className="rounded-xl border border-white/10 bg-card p-6"
          >
            <h3 className="text-lg font-semibold">Slide {slide.slide_number}: {slide.subtopic}</h3>
            <p className="mt-3 text-muted">{slide.clean_explanation}</p>

            <div className="mt-4 grid gap-4 md:grid-cols-2">
              <div>
                <h4 className="font-medium">Key formulas</h4>
                {slide.key_formulas.length ? slide.key_formulas.map((f) => <BlockMath key={f} math={f} />) : <p className="text-sm text-muted">No formulas found.</p>}
              </div>
              <div>
                <h4 className="font-medium">Definitions</h4>
                <ul className="list-disc pl-5 text-sm text-muted">
                  {slide.key_definitions.map((d) => <li key={d}>{d}</li>)}
                </ul>
              </div>
            </div>

            <div className="mt-4">
              <h4 className="font-medium">Practice questions</h4>
              <ul className="mt-2 space-y-2 text-sm">
                {slide.practice_questions.map((q, idx) => (
                  <li key={idx} className="rounded-md border border-white/10 p-3">
                    <span className="mr-2 rounded bg-white/10 px-2 py-0.5 text-xs uppercase">{q.difficulty}</span>
                    {q.question}
                  </li>
                ))}
              </ul>
            </div>
          </motion.article>
        ))}
      </div>
    </section>
  );
}
