'use client';

import { motion } from 'framer-motion';

const cards = [
  { title: 'Lectures uploaded', value: '12' },
  { title: 'Slides summarized', value: '284' },
  { title: 'Questions generated', value: '931' },
];

export default function DashboardPage() {
  return (
    <section>
      <h2 className="text-3xl font-semibold">Dashboard</h2>
      <p className="mt-2 text-muted">A calm view of your learning system.</p>
      <div className="mt-8 grid grid-cols-1 gap-4 md:grid-cols-3">
        {cards.map((card, i) => (
          <motion.article
            key={card.title}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: i * 0.08 }}
            className="rounded-xl border border-white/10 bg-card p-5"
          >
            <p className="text-sm text-muted">{card.title}</p>
            <p className="mt-2 text-3xl font-semibold">{card.value}</p>
          </motion.article>
        ))}
      </div>
    </section>
  );
}
