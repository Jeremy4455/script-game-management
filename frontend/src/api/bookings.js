import api from './request'

export function getBookings(params) {
  return api.get('/bookings/', { params })
}

export function createBooking(data) {
  return api.post('/bookings/', data)
}

export function updateBooking(id, data) {
  return api.put(`/bookings/${id}/`, data)
}
