const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

export async function uploadLecture(file: File) {
  const formData = new FormData();
  formData.append('file', file);
  const res = await fetch(`${API_BASE}/study/upload`, { method: 'POST', body: formData });
  if (!res.ok) throw new Error('Upload failed');
  return res.json();
}

export async function processLecture(id: number) {
  const res = await fetch(`${API_BASE}/study/${id}/process`, { method: 'POST' });
  if (!res.ok) throw new Error('Processing failed to start');
  return res.json();
}

export async function fetchLecture(id: number) {
  const res = await fetch(`${API_BASE}/study/${id}`);
  if (!res.ok) throw new Error('Unable to fetch lecture');
  return res.json();
}
