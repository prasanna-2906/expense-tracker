export default function AlertBanner({ alert }) {
  return (
    <div className={`banner banner--${alert.level}`} role="alert">
      <strong>{alert.level === "exceeded" ? "Over budget" : "Close to the limit"}</strong>
      <span>{alert.message}</span>
    </div>
  );
}
