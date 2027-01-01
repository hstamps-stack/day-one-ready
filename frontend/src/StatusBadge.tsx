export function StatusBadge({ ready }: { ready: boolean }) {
  const colors = ready ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'

  return (
    <span className={`rounded px-2 py-1 text-sm ${colors}`}>
      {ready ? 'Ready' : 'Not ready'}
    </span>
  )
}