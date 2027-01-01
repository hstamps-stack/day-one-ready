import { useEffect, useState } from 'react'

type Result<T> =
  | { status: 'loading' }
  | { status: 'error'; message: string }
  | { status: 'success'; data: T }

export function useApi<T>(path: string): Result<T> {
  const [result, setResult] = useState<Result<T>>({ status: 'loading' })

  useEffect(() => {
    const controller = new AbortController()

    async function load() {
      setResult({ status: 'loading' })
      try {
        const response = await fetch(`/api${path}`, { signal: controller.signal })
        if (response.status === 404) {
          setResult({ status: 'error', message: 'Not found.' })
          return
        }
        if (!response.ok) throw new Error('Request failed')
        const data: T = await response.json()
        setResult({ status: 'success', data })
      } catch {
        if (controller.signal.aborted) return
        setResult({
          status: 'error',
          message: 'Could not load data. Is the backend running?',
        })
      }
    }

    load()
    return () => controller.abort()
  }, [path])

  return result
}