// Session expirée ou révoquée pendant l'utilisation : le serveur répond 401 et l'application revient à la connexion.
import client from './client';

let handler = null;
export const onSessionExpired = (fn) => { handler = fn; };

client.interceptors.response.use(undefined, (error) => {
  const url = error?.config?.url ?? '';
  // le 401 d'une tentative de connexion (mot de passe faux) n'est pas une session expirée
  if (error?.response?.status === 401 && !url.includes('/api/auth/')) handler?.();
  return Promise.reject(error);
});
