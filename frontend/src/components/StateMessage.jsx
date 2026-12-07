
export default function StateMessage({ loading, error, onRetry }) {
  if (loading) return <p className="state">Loading…</p>;
  if (error)
    return (
      <div className="state state--error" role="alert">
        <p>{error}</p>
        {onRetry && <button className="btn btn--ghost" onClick={onRetry}>Try again</button>}
      </div>
    );
  return null;
}
