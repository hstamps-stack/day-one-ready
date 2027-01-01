import { Link, useParams } from 'react-router'
import { StatusBadge } from '../StatusBadge'
import { useApi } from '../useApi'

type Readiness = {
  person: string
  ready: boolean
  reasons: { item: string | null; problem: string }[]
}

export function PersonDetail() {
  const { id } = useParams()
  const result = useApi<Readiness>(`/people/${id}/readiness`)

  return (
    <>
      <Link to="/" className="text-blue-700 underline">
        Back to all people
      </Link>

      {result.status === 'loading' && <p className="mt-4">Loading...</p>}
      {result.status === 'error' && (
        <p role="alert" className="mt-4">
          {result.message}
        </p>
      )}
      {result.status === 'success' && (
        <>
          <div className="mt-4 flex items-center gap-3">
            <h2 className="text-xl font-semibold">{result.data.person}</h2>
            <StatusBadge ready={result.data.ready} />
          </div>

          {result.data.ready ? (
            <p className="mt-4">Everything is assigned and tested.</p>
          ) : (
            <ul className="mt-4 divide-y divide-gray-200 rounded border border-gray-300">
              {result.data.reasons.map((reason) => (
                <li
                  key={reason.item ?? reason.problem}
                  className="flex justify-between p-4"
                >
                  <span className="font-medium">{reason.item ?? 'Checklist'}</span>
                  <span className="text-red-800">{reason.problem}</span>
                </li>
              ))}
            </ul>
          )}
        </>
      )}
    </>
  )
}