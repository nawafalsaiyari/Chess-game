package chessGameProject;

public class Night extends Piece{
	public Night(Color c) {
		super(c);
		value=3;
		first=true;
	}
	public boolean legalMove(Piece[][] board, Position from, Position to) {
		return canLandOn(board,from,to) && isMovingLShape(from,to);
	}
	private boolean isMovingLShape(Position from, Position to) {
		int rowDiff = Math.abs(from.getRow()-to.getRow());
		int colDiff= Math.abs(from.getColumn()-to.getColumn());
		return (rowDiff == 1 && colDiff == 2)//row +- 1, col +-2
				||
				(rowDiff == 2 && colDiff == 1);//row +-2, col +-1
	}
	public String toString() {
		return (this.color ==Color.WHITE)? "N":"n";
	}
}
