import type { Offer } from '../types'

type Props = {
  offers: Offer[]
  sortBy: 'price' | 'eta'
  onlyInStock: boolean
}

export function ComparisonTable({ offers, sortBy, onlyInStock }: Props) {
  const filtered = offers
    .filter((o) => (onlyInStock ? o.in_stock : true))
    .sort((a, b) => {
      if (sortBy === 'eta') {
        return (a.delivery_eta_minutes ?? 9999) - (b.delivery_eta_minutes ?? 9999)
      }
      return Number(a.price) - Number(b.price)
    })

  const lowest = filtered.length ? Math.min(...filtered.map((o) => Number(o.price))) : null

  return (
    <div className='table-responsive rounded-4 border bg-white shadow-sm'>
      <table className='table table-hover align-middle mb-0'>
        <thead className='table-light'>
          <tr>
            <th>Product</th>
            <th>Store</th>
            <th>Price</th>
            <th>ETA</th>
            <th>Stock</th>
            <th>Confidence</th>
            <th>Link</th>
          </tr>
        </thead>
        <tbody>
          {filtered.map((offer) => {
            const isLowest = lowest !== null && Number(offer.price) === lowest
            return (
              <tr key={offer.id}>
                <td>{offer.title}</td>
                <td className='text-capitalize'>{offer.store}</td>
                <td>
                  <span className={isLowest ? 'badge text-bg-success' : ''}>
                    {offer.currency} {offer.price}
                  </span>
                </td>
                <td>{offer.delivery_eta_minutes ? `${offer.delivery_eta_minutes} min` : '-'}</td>
                <td>{offer.in_stock ? 'In stock' : 'Out of stock'}</td>
                <td>{Math.round(offer.confidence * 100)}%</td>
                <td>
                  {offer.product_url ? (
                    <a href={offer.product_url} target='_blank' rel='noreferrer' className='btn btn-sm btn-outline-primary'>
                      Open Product
                    </a>
                  ) : (
                    '-'
                  )}
                </td>
              </tr>
            )
          })}
        </tbody>
      </table>
    </div>
  )
}
