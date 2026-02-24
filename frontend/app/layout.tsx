import './globals.css';
import type { Metadata } from 'next';
import { Sidebar } from './components/sidebar';

export const metadata: Metadata = {
  title: 'Academic OS',
  description: 'Personal AI-powered academic operating system',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="flex min-h-screen">
          <Sidebar />
          <main className="flex-1 p-8">{children}</main>
        </div>
      </body>
    </html>
  );
}
