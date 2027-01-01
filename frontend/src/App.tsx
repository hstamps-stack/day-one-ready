import { useEffect, useState } from 'react'

type Person = {
  id: number
  name: string
  start_date: string
  ready: boolean
}

function formatDate(date: string) {
  return new Date(date).toLocaleDateString('en-US', {
    dateStyle: 'medium',
    timeZone: 'UTC',
  })
}

export default function App() {
  const [people, setPeople] = useState<Person[] | null>(null)
  const [error, setError] = useState(false)

  useEffect(() => {
    async function loadPeople() {
      try {
        const response = await fetch('/api/people')
        if (!response.ok) throw new Error('Request failed')
        setPeople(await response.json())
      } catch {
        setError(true)
      }
    }
    loadPeople()
  }, [])

  return (
    <main className="mx-auto max-w-2xl p-6">
      <h1 className="text-2xl font-bold">Day-One Ready</h1>

      {error && (
        <p role="alert" className="mt-4 text-red-700">
          Could not load people. Is the backend running?
        </p>
      )}
      {!error && people === null && <p className="mt-4">Loading...</p>}
      {people?.length === 0 && <p className="mt-4">No new hires yet.</p>}

      <ul className="mt-4 space-y-2">
        {people?.map((person) => (
          <li
            key={person.id}
            className="flex items-center justify-between rounded border border-gray-300 p-4"
          >
            <div>
              <p className="font-medium">{person.name}</p>
              <p className="text-sm text-gray-600">
                Starts {formatDate(person.start_date)}
              </p>
            </div>
            <span
              className={
                person.ready
                  ? 'rounded bg-green-100 px-2 py-1 text-sm text-green-800'
                  : 'rounded bg-red-100 px-2 py-1 text-sm text-red-800'
              }
            >
              {person.ready ? 'Ready' : 'Not ready'}
            </span>
          </li>
        ))}
      </ul>
    </main>
  )
}