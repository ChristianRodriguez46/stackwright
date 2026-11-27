import { Trash2 } from "lucide-react"

export function Good({ id }: { id: string }) {
  return (
    <div className="flex flex-col gap-4 bg-card text-card-foreground">
      <label htmlFor="email">Email</label>
      <input id="email" type="email" autoComplete="email" />
      <label>
        Name
        <input type="text" />
      </label>
      <input type="search" aria-label="Search" />
      <input type="hidden" name="csrf" />
      <button aria-label="Delete item" onClick={() => remove()}>
        <Trash2 aria-hidden="true" />
      </button>
      <button
        className="outline-none focus-visible:ring-2 focus-visible:ring-ring"
        onClick={() => go()}
      >
        Save changes
      </button>
      <img src="/a.png" alt="" />
      <a href="#top">Back to top</a>
      <Dialog>
        <DialogContent>
          <DialogTitle>Delete item</DialogTitle>
        </DialogContent>
      </Dialog>
    </div>
  )
}
