import { BrowserRouter, Route, Routes } from 'react-router'
import { PeopleList } from './pages/PeopleList'
import { PersonDetail } from './pages/PersonDetail'

export default function App() {
  return (
    <BrowserRouter>
      <main className="mx-auto max-w-2xl p-6">
        <h1 className="mb-4 text-2xl font-bold">Day-One Ready</h1>
        <Routes>
          <Route path="/" element={<PeopleList />} />
          <Route path="/people/:id" element={<PersonDetail />} />
          <Route path="*" element={<p>Page not found.</p>} />
        </Routes>
      </main>
    </BrowserRouter>
  )
}