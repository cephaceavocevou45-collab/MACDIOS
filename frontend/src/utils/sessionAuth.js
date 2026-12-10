// Seul un refus explicite d'authentification confirme que la session est expirée.
export function sessionExpireeConfirmee(erreur) {
  return erreur?.response?.status === 401;
}
