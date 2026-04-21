import api from './request'

export function getScripts(params) {
  return api.get('/scripts/', { params })
}

export function getScript(id) {
  return api.get(`/scripts/${id}/`)
}

export function favoriteScript(id) {
  return api.post(`/scripts/${id}/favorite/`)
}

export function getScriptReviews(scriptId, params) {
  return api.get(`/scripts/${scriptId}/reviews/`, { params })
}

export function createScriptReview(scriptId, data) {
  return api.post(`/scripts/${scriptId}/reviews/`, data)
}
