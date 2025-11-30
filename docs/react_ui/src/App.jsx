import React, { useState } from 'react'

import { io } from 'socket.io-client'
const socket = io(window.location.origin.replace('http', 'ws').replace(':8080', ':5000'))

socket.on('connect', ()=>{ console.log('socket connected') })
socket.on('odom', (d)=>{ window._telemetry_odom = d })
socket.on('obstacle_list', (d)=>{ window._telemetry_obs = d })

export default function App(){
  const [view, setView] = useState('portfolio')
  const [urdu, setUrdu] = useState('')
  const [cards, setCards] = useState([])

  const sample = 'hello tehreem apka portfolio mainy dekha hy portfolio ko thora professional bnao aur'
  const translate = (text)=>{
    // simple mapping fallback
    if(!text) return '(no input)'
    return text.replace(/apka/gi,'your').replace(/dekha/gi,'saw').replace(/bnao/gi,'make').replace(/aur/gi,'and')
  }

  const onTranslate = ()=>{
    const eng = translate(urdu)
    const card = {eng, urdu}
    setCards([card, ...cards].slice(0,8))
  }

  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-800 text-slate-100 font-sans">
      <header className="flex items-center justify-between p-6 bg-slate-900/30 backdrop-blur">
        <div className="flex items-center gap-4">
          <div className="w-12 h-12 rounded-lg bg-gradient-to-br from-cyan-400 to-sky-600 flex items-center justify-center font-bold text-slate-900">MX</div>
          <div>
            <div className="font-bold text-lg">Mazhar Ali</div>
            <div className="text-sm text-slate-400">AI Engineer · Web Developer · Data Analyst</div>
          </div>
        </div>
        <nav className="flex gap-3">
          <button className="px-3 py-1 rounded bg-sky-500 text-slate-900 font-semibold" onClick={()=>setView('portfolio')}>Portfolio</button>
          <button className="px-3 py-1 rounded bg-slate-700/40" onClick={()=>setView('dashboard')}>Dashboard</button>
          <button className="px-3 py-1 rounded bg-slate-700/40" onClick={()=>setView('translate')}>Translate</button>
        </nav>
      </header>

      <main className="max-w-6xl mx-auto p-6 grid md:grid-cols-3 gap-6">
        <section className="md:col-span-2 space-y-6">
          {view==='portfolio' && (
            <div className="bg-slate-800 rounded-xl p-6">
              <h1 className="text-2xl font-bold">Catboat‑X — Portfolio</h1>
              <p className="text-slate-400 mt-2">Next-gen autonomous catamaran: solar + hydro-electric hybrid, AI navigation, self-balancing twin hull, panoramic cockpit, auto-dock.</p>

              <div className="mt-4 grid grid-cols-2 gap-4">
                <div className="bg-slate-900 p-4 rounded-lg">
                  <h3 className="font-semibold">Autonomy Stack</h3>
                  <p className="text-slate-400 text-sm">ROS2 · Nav2 · EKF · LiDAR/Camera Fusion</p>
                </div>
                <div className="bg-slate-900 p-4 rounded-lg">
                  <h3 className="font-semibold">Power System</h3>
                  <p className="text-slate-400 text-sm">60 kWh battery · 1.8 kW solar · hydro regen</p>
                </div>
                <div className="bg-slate-900 p-4 rounded-lg">
                  <h3 className="font-semibold">Mechanical Design</h3>
                  <p className="text-slate-400 text-sm">Twin-hull with active trim, wave-piercing bows</p>
                </div>
                <div className="bg-slate-900 p-4 rounded-lg">
                  <h3 className="font-semibold">Docking & Safety</h3>
                  <p className="text-slate-400 text-sm">Auto-dock, ultrasonic assist, redundant compute</p>
                </div>
              </div>
            </div>
          )}

          {view==='dashboard' && (
            <div className="bg-slate-800 rounded-xl p-6">
              <h2 className="text-xl font-bold">Catboat‑X Dashboard (Demo)</h2>
              <div className="mt-4 grid grid-cols-3 gap-4">
                <div className="bg-slate-900 p-4 rounded-lg text-center">
                  <div className="text-sm text-slate-400">Speed</div>
                  <div className="text-2xl font-bold">{(window._telemetry_odom && Math.hypot(window._telemetry_odom.x, window._telemetry_odom.y)).toFixed(2) || 3.2}</div>
                  <div className="text-xs text-slate-400">knots</div>
                </div>
                <div className="bg-slate-900 p-4 rounded-lg text-center">
                  <div className="text-sm text-slate-400">Battery</div>
                  <div className="text-2xl font-bold">78%</div>
                </div>
                <div className="bg-slate-900 p-4 rounded-lg text-center">
                  <div className="text-sm text-slate-400">Autonomy</div>
                  <div className="text-2xl font-bold">Assisted</div>
                </div>
              </div>

              <div className="mt-6 grid grid-cols-2 gap-4">
                <div className="bg-slate-900 rounded-lg p-4"><div>Map placeholder</div><pre className="text-xs mt-2 text-slate-400">{JSON.stringify(window._telemetry_obs || [], null, 2)}</pre></div>
                <div className="bg-slate-900 rounded-lg p-4">Recent Events<ul className="text-slate-400 text-sm mt-2"><li>12:44 — Docking assist completed</li><li>10:11 — Minor course correction</li></ul></div>
              </div>
            </div>
          )}

          {view==='translate' && (
            <div className="bg-slate-800 rounded-xl p-6">
              <h2 className="text-xl font-bold">Translate & Create UI Card</h2>
              <p className="text-slate-400 mt-2">Paste Urdu text and press Translate to create an English UI card.</p>
              <textarea className="w-full mt-3 p-3 bg-slate-900 rounded text-slate-100" rows={6} value={urdu} onChange={e=>setUrdu(e.target.value)} placeholder="Paste Urdu text here"></textarea>
              <div className="flex gap-3 mt-3">
                <button className="px-4 py-2 bg-cyan-500 text-slate-900 rounded font-semibold" onClick={onTranslate}>Translate</button>
                <button className="px-4 py-2 bg-emerald-500 text-slate-900 rounded" onClick={()=>setUrdu(sample)}>Insert Sample Urdu</button>
              </div>

              <div className="mt-4 space-y-3">
                {cards.map((c,idx)=> (
                  <div key={idx} className="bg-slate-900 p-3 rounded">
                    <div className="font-semibold">Translated (English)</div>
                    <div className="text-slate-200 mt-1">{c.eng}</div>
                    <div className="text-slate-400 text-sm mt-1">Source (Urdu): {c.urdu}</div>
                  </div>
                ))}
              </div>
            </div>
          )}

        </section>

        <aside className="space-y-4">
          <div className="bg-slate-800 rounded-xl p-4">
            <div className="font-bold">Quick Stats</div>
            <div className="mt-2 grid grid-cols-3 gap-2 text-center">
              <div><div className="font-semibold">60 kWh</div><div className="text-slate-400 text-xs">Battery</div></div>
              <div><div className="font-semibold">6 kW</div><div className="text-slate-400 text-xs">Cruise</div></div>
              <div><div className="font-semibold">8 hrs</div><div className="text-slate-400 text-xs">Endurance</div></div>
            </div>
          </div>

          <div className="bg-slate-800 rounded-xl p-4">
            <div className="font-bold">Skills & Tools</div>
            <div className="text-slate-400 text-sm mt-2">AI Engineering · Embedded · Marine Design · Data Analysis</div>
            <div className="flex gap-2 flex-wrap mt-3"><span className="bg-slate-700 px-2 py-1 rounded text-xs">PyTorch</span><span className="bg-slate-700 px-2 py-1 rounded text-xs">ROS2</span><span className="bg-slate-700 px-2 py-1 rounded text-xs">Docker</span></div>
          </div>

          <div className="bg-slate-800 rounded-xl p-4">
            <div className="font-bold">Downloads</div>
            <a className="block mt-2 text-sky-400" href="#">Download ZIP (full app)</a>
            <a className="block mt-1 text-sky-400" href="#">GitHub Repo</a>
          </div>
        </aside>
      </main>
    </div>
  )
}
