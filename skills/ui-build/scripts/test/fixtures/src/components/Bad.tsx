import { Trash2 } from "lucide-react"

export function Bad() {
  return (
    <div className="space-y-4 bg-blue-500 text-white p-[13px] transition-all">
      <div onClick={() => alert("x")}>Click me</div>
      <button onClick={() => remove()}>
        <Trash2 />
      </button>
      <input type="text" placeholder="Email" />
      <button className="outline-none">Go</button>
      <p style={{ color: "#4f46e5" }}>Hello 🚀</p>
      <img src="/a.png" />
      <a href="#top">Top</a>
      <div className="dark:bg-slate-900">x</div>
    </div>
  )
}

export function Modal() {
  return (
    <Dialog>
      <DialogContent>No title here</DialogContent>
    </Dialog>
  )
}
