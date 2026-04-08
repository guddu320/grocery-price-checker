export type Product = {
  id: number
  canonical_name: string
  brand: string
  unit_value: number | null
  unit_type: string
  normalized_key: string
}

export type Offer = {
  id: number
  store: string
  title: string
  source_product_id: string
  price: string
  currency: string
  in_stock: boolean
  delivery_eta_minutes: number | null
  product_url: string
  image_url: string
  confidence: number
  product: Product
}

export type SourceStatus = {
  status: 'ok' | 'partial' | 'failed'
  message: string
  count: number
}

export type SearchResponse = {
  id: string
  query: string
  location: string
  status: string
  source_statuses: Record<string, SourceStatus>
  offers: Offer[]
}
