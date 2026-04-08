import { useMemo, useState } from 'react'
import { ComparisonTable } from '../components/ComparisonTable'
import type { SearchResponse } from '../types'

const API_BASE = import.meta.env.VITE_API_BASE ?? 'http://localhost:8000/api'

export function SearchPage() {
  const [query, setQuery] = useState('milk')
  const [location, setLocation] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [result, setResult] = useState<SearchResponse | null>(null)
  const [sortBy, setSortBy] = useState<'price' | 'eta'>('price')
  const [onlyInStock, setOnlyInStock] = useState(true)

  const stores = useMemo(() => {
    const names = new Set((result?.offers ?? []).map((o) => o.store))
    return Array.from(names)
  }, [result])

  const sourceStatuses = result?.source_statuses ?? {}

  const onSearch = async (event: React.FormEvent) => {
    event.preventDefault()
    if (!query.trim()) return

    setLoading(true)
    setError('')
    try {
      const params = new URLSearchParams({ query, location })
      const response = await fetch(`${API_BASE}/search/?${params.toString()}`)
      if (!response.ok) throw new Error('Search failed')
      const data = (await response.json()) as SearchResponse
      setResult(data)
    } catch (_e) {
      setError('Could not load results right now. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const statusBadgeClass = (status: string) => {
    if (status === 'ok') return 'text-bg-success'
    if (status === 'partial') return 'text-bg-warning'
    return 'text-bg-danger'
  }

  return (
    <div className='min-vh-100 bg-body-tertiary'>
      <div className='container py-4 py-md-5'>
        <header className='mb-4'>
          <h1 className='display-6 fw-bold mb-2'>Grocery Price Comparator</h1>
          <p className='text-secondary mb-0'>Compare Amazon, Blinkit, Zepto, and Instamart prices in one place.</p>
        </header>

        <form className='card border-0 shadow-sm rounded-4 p-3 p-md-4 mb-4 sticky-top search-card' onSubmit={onSearch}>
          <div className='row g-2 g-md-3 align-items-end'>
            <div className='col-12 col-md-6'>
              <label className='form-label'>Product</label>
              <input className='form-control form-control-lg' value={query} onChange={(e) => setQuery(e.target.value)} placeholder='Search e.g. Aashirvaad atta 1kg' />
            </div>
            <div className='col-12 col-md-4'>
              <label className='form-label'>Location</label>
              <input className='form-control form-control-lg' value={location} onChange={(e) => setLocation(e.target.value)} placeholder='City or pincode' />
            </div>
            <div className='col-12 col-md-2 d-grid'>
              <button className='btn btn-primary btn-lg' type='submit' disabled={loading}>
                {loading ? 'Searching...' : 'Search'}
              </button>
            </div>
          </div>
        </form>

        {error && <div className='alert alert-danger'>{error}</div>}

        {loading && (
          <div className='row g-3'>
            {Array.from({ length: 4 }).map((_, i) => (
              <div className='col-12' key={i}>
                <div className='placeholder-glow card rounded-4 border-0 shadow-sm p-4'>
                  <span className='placeholder col-12 mb-2'></span>
                  <span className='placeholder col-8'></span>
                </div>
              </div>
            ))}
          </div>
        )}

        {!!result && !loading && (
          <>
            <section className='d-flex flex-wrap justify-content-between align-items-center mb-3 gap-2'>
              <div className='d-flex gap-2 flex-wrap'>
                {stores.map((store) => (
                  <span key={store} className='badge text-bg-light border text-capitalize'>{store}</span>
                ))}
              </div>
              <div className='d-flex gap-2'>
                <select className='form-select' value={sortBy} onChange={(e) => setSortBy(e.target.value as 'price' | 'eta')}>
                  <option value='price'>Sort by lowest price</option>
                  <option value='eta'>Sort by fastest ETA</option>
                </select>
                <div className='form-check form-switch pt-2'>
                  <input className='form-check-input' type='checkbox' checked={onlyInStock} onChange={(e) => setOnlyInStock(e.target.checked)} />
                  <label className='form-check-label'>In stock only</label>
                </div>
              </div>
            </section>

            <section className='mb-3 d-flex gap-2 flex-wrap'>
              {Object.entries(sourceStatuses).map(([source, state]) => (
                <span key={source} className={`badge ${statusBadgeClass(state.status)} text-capitalize`} title={state.message || ''}>
                  {source}: {state.status} ({state.count})
                </span>
              ))}
            </section>

            <ComparisonTable offers={result.offers} sortBy={sortBy} onlyInStock={onlyInStock} />
          </>
        )}
      </div>
    </div>
  )
}
