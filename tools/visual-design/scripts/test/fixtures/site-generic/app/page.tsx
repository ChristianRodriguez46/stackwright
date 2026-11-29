import { Inter } from "next/font/google";
import { Rocket, Shield } from "lucide-react";
import { FaBolt } from "react-icons/fa";

const inter = Inter({ subsets: ["latin"] });

export default function Home() {
  return (
    <main className={`${inter.className} min-h-screen bg-white`}>
      <section className="bg-gradient-to-r from-indigo-500 to-purple-600 text-white">
        <p className="text-xs uppercase tracking-widest text-indigo-200">Introducing Nexus AI</p>
        <h1 className="text-5xl font-bold bg-clip-text text-transparent">Supercharge your workflow</h1>
        <p>Unlock the power of seamless collaboration — built for modern teams.</p>
        <p>Trusted by 10,000+ teams · 99.9% uptime · SOC 2</p>
        <button className="rounded-lg bg-indigo-600 px-4 py-2 transition-all">Get started</button>
        <a href="/docs">Learn more →</a>
      </section>
      <section className="grid grid-cols-3 gap-6">
        <div className="rounded-lg border shadow-xl p-6 border-l-4 border-indigo-500">&#x1F680; Fast</div>
        <div className="rounded-lg border shadow-xl p-6">{"\u{1F512}"} Secure</div>
        <div className="rounded-lg border shadow-xl p-6 bg-[#7c3aed]">&#9889; Powerful</div>
        <div className="rounded-lg p-6 font-mono text-xs uppercase">v2.0 — beta</div>
      </section>
      <footer className="rounded-lg">© 2023 Acme Inc. Lorem ipsum dolor. Our team is genuinely, truly honest — always — ever — more.</footer>
      <p className="rounded-lg">3x faster deploys, ensuring a smooth start.</p>
      <p className="rounded-lg">Here are 3 reasons to switch.</p>
    </main>
  );
}
