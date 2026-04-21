import api from './request'

export function getSessions(params) {
  return api.get('/sessions/', { params })
}

export function getSession(id) {
  return api.get(`/sessions/${id}/`)
}

export function createSession(data) {
  return api.post('/sessions/', data)
}

export function updateSession(id, data) {
  return api.put(`/sessions/${id}/`, data)
}

export function deleteSession(id) {
  return api.delete(`/sessions/${id}/`)
}

export function getOpenSessions(params) {
  return api.get('/sessions/open_sessions/', { params })
}

export function joinSession(id, data) {
  return api.post(`/sessions/${id}/join/`, data)
}

export function getRooms() {
  return api.get('/rooms/')
}

export function createRoom(data) {
  return api.post('/rooms/', data)
}

export function updateRoom(id, data) {
  return api.put(`/rooms/${id}/`, data)
}

export function deleteRoom(id) {
  return api.delete(`/rooms/${id}/`)
}
