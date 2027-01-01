import { Link } from 'react-router'
import { StatusBadge } from '../StatusBadge'
import { useApi } from '../useApi'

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

export function PeopleList() {
  const result = useApi<Person[]>('/people')

  if (result.status === 'loading') return <p>Loading...</p>
  if (result.status === 'error') return <p role="alert">{result.message}</p>
  if (result.data.length === 0) return <p>No new hires yet.</p>

  return (
    <ul className="space-y-2">
      {result.data.map((person) => (
        <li key={person.id}>
          <Link
            to={`/people/${person.id}`}
            className="flex items-center justify-between rounded border border-gray-300 p-4 hover:bg-gray-50"
          >
            <span>
              <span className="block font-medium">{person.name}</span>
              <span className="block text-sm text-gray-600">
                Starts {formatDate(person.start_date)}
              </span>
            </span>
            <StatusBadge ready={person.ready} />
          </Link>
        </li>
      ))}
    </ul>
  )
}